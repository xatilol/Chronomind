from servicios.contratos import IServicioHorarios


# Principio de responsabilidad única (SRP)
# Principio de inversión de dependencias (DIP)
# Inyección de dependencias
# Impide borrar o quitar lo que ya usan los horarios creados
class ReglasIntegridad:
    def __init__(self, horarios: IServicioHorarios):
        self.__horarios = horarios

    def verificarAsignaturaLibre(self, asignatura):
        if self.__horarios.clasesUsando(lambda m: m.asignatura is asignatura):
            raise ValueError("Esa materia ya está en horarios creados; elimine primero esos horarios.")

    def verificarDocenteLibre(self, docente):
        if self.__horarios.clasesUsando(lambda m: m.docente is docente):
            raise ValueError("Ese docente tiene clases en horarios creados.")

    def verificarVinculosDocente(self, docente, vinculos):
        usadas = {(m.carrera, m.asignatura) for m in self.__horarios.clasesUsando(lambda m: m.docente is docente)}
        if not usadas <= set(vinculos):
            raise ValueError("No puede desvincular una materia que ya tiene clases con este docente.")

    def verificarSalonLibre(self, salon):
        if self.__horarios.clasesUsando(lambda m: m.salon is salon):
            raise ValueError("Ese salón tiene clases en horarios creados.")

    def verificarParaleloLibre(self, paralelo):
        if any(h.paralelo is paralelo for h in self.__horarios.horarios()):
            raise ValueError("Ese paralelo tiene horarios creados; elimínelos primero.")

    def verificarSabadoLibre(self, carrera, nivel):
        if self.__horarios.clasesUsando(lambda m: m.carrera is carrera and m.nivel == nivel
                                        and m.franjaHoraria.diaSemana == "Sábado"):
            raise ValueError("Ese semestre ya tiene clases los sábados en horarios creados.")
