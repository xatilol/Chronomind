from dominio.franja_horaria import FranjaHoraria
from servicios.contratos import (IServicioCarreras, IServicioDocentes, IServicioHorarios,
                                 IServicioParalelos, IServicioSalones)
from servicios.editor_horario import EditorHorario


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Patrón Observer
# Guarda y consulta los horarios creados y les conecta los observadores
class ServicioHorarios(IServicioHorarios):
    def __init__(self, repositorio, carreras: IServicioCarreras, docentes: IServicioDocentes,
                 salones: IServicioSalones, paralelos: IServicioParalelos, observadores, fabricaBuilder):
        self.__repositorio = repositorio
        self.__carreras = carreras
        self.__docentes = docentes
        self.__salones = salones
        self.__paralelos = paralelos
        self.__observadores = list(observadores)  # Observadores inyectados
        self.__fabricaBuilder = fabricaBuilder    # fábrica del Builder inyectada
        self.__horarios = []
        self.__avisos = []
        for d in repositorio.cargar():
            self.__reconstruir(d)

    # Rearma un horario leído del JSON con el Builder; omite con aviso las clases que ya no son válidas
    def __reconstruir(self, d):
        carrera = self.__carreras.buscarCarrera(d["carrera"])
        paralelo = self.__paralelos.buscarParalelo(carrera, d["nivel"], d["paralelo"]) if carrera else None
        if paralelo is None:
            self.__avisos.append(f"Horario {d.get('idHorario')} omitido: carrera o paralelo inexistente.")
            return
        horario = (self.__fabricaBuilder().conId(d["idHorario"]).conPeriodo(d["periodo"]).conCarrera(carrera)
                   .conNivel(d["nivel"]).conParalelo(paralelo).construir())
        self.suscribirObservadores(horario)
        malla = carrera.mostrarMallaCurricular()
        for m in d.get("materias", []):
            try:
                horario.agregarMateria(m["idClase"], malla.buscarAsignatura(m["idAsignatura"]),
                                       self.__docentes.buscarDocente(m["idDocente"]),
                                       self.__salones.buscarSalon(m["idSalon"]),
                                       FranjaHoraria.desde_diccionario(m["franjaHoraria"]), self.__horarios)
            except (ValueError, AttributeError) as error:
                self.__avisos.append(f"Clase {m.get('idClase')} omitida: {error}")
        self.__horarios.append(horario)

    def avisosCarga(self):
        return self.__avisos.copy()

    def guardar(self):
        self.__repositorio.guardar([h.a_diccionario() for h in self.__horarios])

    def horarios(self):
        return self.__horarios.copy()

    def buscarHorario(self, carrera, nivel, letra, periodo):
        return next((h for h in self.__horarios if h.carrera is carrera and h.nivel == nivel
                     and h.paralelo.letraParalelo == letra and h.periodo == periodo), None)

    def suscribirObservadores(self, horario):
        for observador in self.__observadores:
            horario.suscribir(observador)

    def registrarHorario(self, horario):
        self.suscribirObservadores(horario)
        self.__horarios.append(horario)

    def eliminarHorario(self, horario):
        horario.vaciar()
        self.__horarios.remove(horario)
        self.guardar()

    def clasesUsando(self, criterio):
        return [m for h in self.__horarios for m in h.materias if criterio(m)]

    def iniciarEdicion(self, horario):
        return EditorHorario(horario, self)
