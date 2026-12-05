from servicios.contratos import (IGeneradorHorarios, IServicioAutenticacion, IServicioCarreras,
                                 IServicioDocentes, IServicioHorarios, IServicioParalelos,
                                 IServicioSalones)
from servicios.integridad import ReglasIntegridad


# Patrón Facade
# Principio de inversión de dependencias (DIP)
# Inyección de dependencias
# Único punto de acceso de la interfaz gráfica al sistema
class FachadaChronomind:
    def __init__(self, autenticacion: IServicioAutenticacion, carreras: IServicioCarreras,
                 docentes: IServicioDocentes, salones: IServicioSalones, paralelos: IServicioParalelos,
                 horarios: IServicioHorarios, generador: IGeneradorHorarios,
                 integridad: ReglasIntegridad, registro):
        self.__autenticacion = autenticacion
        self.__carreras = carreras
        self.__docentes = docentes
        self.__salones = salones
        self.__paralelos = paralelos
        self.__horarios = horarios
        self.__generador = generador
        self.__integridad = integridad
        self.__registro = registro
        self.__gestor = None
        self.__claveChoques = None
        self.__choques = []

    # ----- sesión -----
    def iniciarSesion(self, usuario, clave):
        self.__gestor = self.__autenticacion.autenticar(usuario, clave)
        return self.__gestor is not None

    def cerrarSesion(self):
        self.__gestor = None

    @property
    def gestor(self):
        return self.__gestor

    # ----- gestores académicos -----
    def gestores(self):
        return self.__autenticacion.gestores()

    def agregarGestor(self, usuario, nombre, clave):
        self.__autenticacion.agregar(usuario, nombre, clave)

    def cambiarClave(self, gestor, nueva, actual=""):
        if gestor is self.__gestor and not gestor.verificarClave(actual or ""):
            raise ValueError("La contraseña actual no es correcta.")
        self.__autenticacion.cambiarClave(gestor, nueva)

    def cambiarUsuario(self, gestor, nuevoUsuario):
        self.__autenticacion.cambiarUsuario(gestor, nuevoUsuario)

    def eliminarGestor(self, gestor):
        if gestor is self.__gestor:
            raise ValueError("No puede eliminar el gestor con el que inició sesión.")
        self.__autenticacion.eliminar(gestor)

    # ----- consultas -----
    def carreras(self):
        return self.__carreras.carreras()

    def docentes(self):
        return self.__docentes.docentes()

    def salones(self):
        return self.__salones.salones()

    def paralelosDe(self, carrera, nivel):
        return self.__paralelos.paralelosDe(carrera, nivel)

    def nombresEstrategias(self):
        return self.__generador.nombresEstrategias()

    def avisosDeCarga(self):
        return self.__docentes.avisosCarga() + self.__horarios.avisosCarga()

    def registroActividad(self):
        return self.__registro.entradas

    # ----- materias -----
    def guardarMateria(self, carrera, nivel, nombre, horasSemestre, cupos, modalidad,
                       equipos, tipoEquipo, asignatura=None):
        return self.__carreras.guardarMateria(carrera, nivel, nombre, horasSemestre, cupos,
                                              modalidad, equipos, tipoEquipo, asignatura)

    def eliminarMateria(self, carrera, asignatura):
        self.__integridad.verificarAsignaturaLibre(asignatura)
        self.__docentes.desvincularAsignatura(carrera, asignatura)
        self.__carreras.eliminarAsignatura(carrera, asignatura)

    def tieneSabado(self, carrera, nivel):
        return carrera.mostrarMallaCurricular().tieneSabado(nivel)

    def definirSabado(self, carrera, nivel, valor):
        if not valor:
            self.__integridad.verificarSabadoLibre(carrera, nivel)
        self.__carreras.definirSabado(carrera, nivel, valor)

    # ----- docentes / salones / paralelos -----
    def guardarDocente(self, cedula, nombre, apellido, titulo, disponibilidad, vinculos):
        existente = self.__docentes.buscarDocente(cedula.strip())
        if existente is not None:
            self.__integridad.verificarVinculosDocente(existente, vinculos)
        self.__docentes.guardarDocente(cedula, nombre, apellido, titulo, disponibilidad, vinculos)

    def eliminarDocente(self, docente):
        self.__integridad.verificarDocenteLibre(docente)
        self.__docentes.eliminarDocente(docente)

    def docentesDe(self, carrera, asignatura):
        return self.__docentes.docentesDe(carrera, asignatura)

    def agregarSalon(self, datos):
        self.__salones.agregarSalon(datos)

    def eliminarSalon(self, salon):
        self.__integridad.verificarSalonLibre(salon)
        self.__salones.eliminarSalon(salon)

    def alternarDisponibilidad(self, salon):
        self.__salones.alternarDisponibilidad(salon)

    def salonesPara(self, asignatura, paralelo):
        return self.__salones.salonesAptos(asignatura, paralelo)

    def agregarParalelo(self, carrera, nivel, letra, capacidad):
        self.__paralelos.agregarParalelo(carrera, nivel, letra, capacidad)

    def eliminarParalelo(self, paralelo):
        self.__integridad.verificarParaleloLibre(paralelo)
        self.__paralelos.eliminarParalelo(paralelo)

    # ----- horarios -----
    def horariosExistentes(self, carrera, nivel, periodo):
        return [h for h in self.__horarios.horarios()
                if h.carrera is carrera and h.nivel == nivel and h.periodo == periodo.strip()]

    def generarHorarios(self, carrera, nivel, periodo, nombreEstrategia):
        if periodo.strip() == "":
            raise ValueError("Indique el período académico (por ejemplo 2026-2).")
        return self.__generador.generar(carrera, nivel, periodo.strip(), nombreEstrategia)

    def horarios(self):
        return sorted(self.__horarios.horarios(),
                      key=lambda h: (h.carrera.nombre, h.nivel, h.paralelo.letraParalelo, h.periodo))

    def eliminarHorario(self, horario):
        self.__horarios.eliminarHorario(horario)

    def iniciarEdicion(self, horario):
        return self.__horarios.iniciarEdicion(horario)

    def resumenOperativo(self):
        horarios = self.__horarios.horarios()
        clave = (self.__registro.total, len(horarios))
        if clave != self.__claveChoques:  # los choques solo se recalculan si los horarios cambiaron
            self.__choques = self.verificarConflictos()
            self.__claveChoques = clave
        salones = self.__salones.salones()
        return {"horarios": len(horarios), "clases": sum(len(h.materias) for h in horarios),
                "faltantes": sum(h.horasFaltantes() for h in horarios), "choques": len(self.__choques),
                "docentes": len(self.__docentes.docentes()),
                "salonesActivos": sum(1 for s in salones if s.disponible), "salones": len(salones)}

    def verificarConflictos(self):
        choques = []
        clases = [m for h in self.__horarios.horarios() for m in h.materias]
        for i, a in enumerate(clases):
            for b in clases[i + 1:]:
                if a.validarChoqueMaterias(b):
                    choques.append(f"{a.asignatura.nombreAsignatura} / {b.asignatura.nombreAsignatura}")
        return choques
