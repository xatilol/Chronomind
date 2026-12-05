from dominio.franja_horaria import FranjaHoraria
from servicios.contratos import IServicioHorarios


# Patrón Memento
# Principio de inversión de dependencias (DIP)
# Inyección de dependencias
# Edición manual de un horario con guardar y descartar cambios
class EditorHorario:
    def __init__(self, horario, servicioHorarios: IServicioHorarios):
        self.__horario = horario
        self.__servicio = servicioHorarios
        self.__memento = horario.crearMemento()
        self.__cambios = False

    @property
    def horario(self):
        return self.__horario

    @property
    def hayCambios(self):
        return self.__cambios

    def agregarClase(self, asignatura, docente, salon, dia, horaInicio, horaFin):
        franja = FranjaHoraria(dia, horaInicio, horaFin)
        clase = self.__horario.agregarMateria(None, asignatura, docente, salon, franja,
                                              self.__servicio.horarios())
        self.__cambios = True
        return clase

    def quitarClase(self, clase):
        self.__horario.quitarMateria(clase)
        self.__cambios = True

    def guardar(self):
        self.__servicio.guardar()
        self.__memento = self.__horario.crearMemento()
        self.__cambios = False

    def descartar(self):
        self.__horario.restaurar(self.__memento)
        self.__cambios = False
