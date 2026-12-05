import unicodedata

from dominio.franja_horaria import FranjaHoraria
from servicios.contratos import (IGeneradorHorarios, IServicioDocentes, IServicioHorarios,
                                 IServicioParalelos, IServicioSalones)


# Encapsulamiento
# Horarios generados y advertencias de una generación
class ResultadoGeneracion:
    def __init__(self):
        self.__horarios = []
        self.__advertencias = []

    @property
    def horarios(self):
        return self.__horarios.copy()

    @property
    def advertencias(self):
        return self.__advertencias

    def agregarHorario(self, horario):
        self.__horarios.append(horario)


# Herencia
# Polimorfismo
# Patrón Strategy
# Principio de inversión de dependencias (DIP)
# Inyección de dependencias
# Genera horarios sin choques de docente, salón ni paralelo con la estrategia elegida
class GeneradorHorarios(IGeneradorHorarios):
    def __init__(self, horarios: IServicioHorarios, docentes: IServicioDocentes,
                 salones: IServicioSalones, paralelos: IServicioParalelos, estrategias):
        # Todas las dependencias son abstracciones (inyección de dependencias).
        self.__horarios = horarios
        self.__docentes = docentes
        self.__salones = salones
        self.__paralelos = paralelos
        self.__estrategias = {e.nombre: e for e in estrategias}

    def nombresEstrategias(self):
        return list(self.__estrategias.keys())

    @staticmethod
    def idHorario(carrera, nivel, letra, periodo):
        sigla = "".join(c for c in unicodedata.normalize("NFKD", carrera.nombre)
                        if c.isascii() and c.isalnum()).upper()[:12]
        return f"H-{sigla}-N{nivel}-{letra}-{periodo}"

    def generar(self, carrera, nivel, periodo, nombreEstrategia):
        estrategia = self.__estrategias[nombreEstrategia]
        resultado = ResultadoGeneracion()
        paralelos = self.__paralelos.paralelosDe(carrera, nivel)
        if not paralelos:
            raise ValueError("Ese nivel no tiene paralelos. Créelos primero en «Paralelos».")
        if not carrera.mostrarMallaCurricular().consultarAsignaturasNivel(nivel):
            raise ValueError("Ese nivel no tiene materias registradas.")
        for paralelo in paralelos:
            anterior = self.__horarios.buscarHorario(carrera, nivel, paralelo.letraParalelo, periodo)
            if anterior is not None:
                self.__horarios.eliminarHorario(anterior)
            horario = paralelo.asignarParHorario(
                self.idHorario(carrera, nivel, paralelo.letraParalelo, periodo), periodo)
            self.__horarios.suscribirObservadores(horario)  # para que cuente horas mientras se arma
            self.__llenar(horario, estrategia, resultado.advertencias)
            self.__horarios.registrarHorario(horario)
            resultado.agregarHorario(horario)
        self.__horarios.guardar()
        return resultado

    # Ubica primero las materias con más horas; si no cabe un bloque, lo intenta hora por hora
    def __llenar(self, horario, estrategia, advertencias):
        etiqueta = f"Paralelo {horario.paralelo.letraParalelo}"
        asignaturas = sorted(horario.carrera.mostrarMallaCurricular().consultarAsignaturasNivel(horario.nivel),
                             key=lambda a: -a.horasSemanales)
        for posicion, asignatura in enumerate(asignaturas):
            docentes = self.__docentes.docentesDe(horario.carrera, asignatura)
            if not docentes:
                advertencias.append(f"{etiqueta} · {asignatura.nombreAsignatura}: no tiene docente vinculado.")
                continue
            salones = self.__salones.salonesAptos(asignatura, horario.paralelo)
            if not asignatura.requiereSalon():
                salones = [None]  # materia virtual: solo ocupa horario
            if not salones:
                advertencias.append(f"{etiqueta} · {asignatura.nombreAsignatura}: no hay salón apto "
                                    f"({asignatura.requisito_espacio.obtener_descripcion()}).")
                continue
            usados = set()
            for i, duracion in enumerate(estrategia.dividir(asignatura.horasSemanales)):
                if not self.__ubicar(horario, asignatura, docentes, salones, duracion, estrategia,
                                     posicion + i, usados):
                    # Si no cabe el bloque completo, se intenta hora por hora.
                    for _ in range(duracion):
                        self.__ubicar(horario, asignatura, docentes, salones, 1, estrategia,
                                      posicion + i, usados)
            faltan = asignatura.horasSemanales - horario.horasRegistradas(asignatura)
            if faltan > 0:
                advertencias.append(f"{etiqueta} · {asignatura.nombreAsignatura}: faltan {faltan} h por ubicar "
                                    f"(sin espacio libre de docente/salón).")

    # Prueba días, horas, docentes y salones hasta que la clase pasa todas las validaciones
    def __ubicar(self, horario, asignatura, docentes, salones, duracion, estrategia, indice, usados):
        dias = estrategia.ordenDias(indice, horario.diasPermitidos())
        dias = [d for d in dias if d not in usados] + [d for d in dias if d in usados]
        otros = self.__horarios.horarios()
        for dia in dias:
            for inicio in estrategia.ordenHoras(duracion):
                franja = FranjaHoraria(dia, inicio, inicio + duracion)
                if franja.cruzaAlmuerzo():
                    continue
                for docente in sorted(docentes, key=lambda d: d.horas):
                    if not docente.comprobarDisponibilidad(franja):
                        continue
                    for salon in salones:
                        try:
                            horario.agregarMateria(None, asignatura, docente, salon, franja, otros)
                        except ValueError:
                            continue
                        usados.add(dia)
                        return True
        return False
