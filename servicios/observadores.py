from datetime import datetime

from patrones.observer import Observador


# Herencia
# Polimorfismo
# Patrón Observer
# Principio de responsabilidad única (SRP)
# Suma o resta las horas del docente cuando se añade o quita una clase
class ObservadorHorasDocente(Observador):
    def actualizar(self, evento, datos):
        if evento == "clase_agregada":
            datos.docente.acumularHorasDadas(datos.duracion)
        elif evento == "clase_quitada":
            datos.docente.liberarHoras(datos.duracion)


# Herencia
# Polimorfismo
# Patrón Observer
# Principio de responsabilidad única (SRP)
# Historial de cambios; el contador total indica cuándo cambiaron los horarios
class RegistroActividad(Observador):
    LIMITE = 200

    def __init__(self):
        self.__entradas = []
        self.__total = 0

    @property
    def total(self):
        return self.__total

    @property
    def entradas(self):
        return self.__entradas.copy()

    def actualizar(self, evento, datos):
        accion = "Añadida" if evento == "clase_agregada" else "Quitada"
        f = datos.franjaHoraria
        texto = (f"{datetime.now():%H:%M:%S} | {accion}: {datos.asignatura.nombreAsignatura} "
                 f"({datos.carrera.nombre} N{datos.nivel} '{datos.paralelo.letraParalelo}') "
                 f"{f.diaSemana} {f.horaInicio}-{f.horaFin} | {datos.docente.nombreCompleto} | "
                 f"{datos.nombreSalon}")
        self.__total += 1
        self.__entradas.append(texto)
        del self.__entradas[:-self.LIMITE]
