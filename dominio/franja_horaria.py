# Encapsulamiento
# Bloque de tiempo (día, hora de inicio y fin); las horas válidas van de 7 a 20
class FranjaHoraria:
    DIAS_LABORABLES = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes")
    SABADO = "Sábado"
    DIAS_SEMANA = DIAS_LABORABLES + (SABADO,)
    ALMUERZO_INICIO = 12
    ALMUERZO_FIN = 13
    HORA_MIN = 7
    HORA_MAX = 20

    def __init__(self, diaSemana, horaInicio, horaFin, jornada=None):
        self.diaSemana = diaSemana
        self.cambiarHoras(horaInicio, horaFin)
        self.jornada = jornada if jornada else self.jornadaPara(horaInicio)

    @property
    def diaSemana(self):
        return self.__diaSemana

    @diaSemana.setter
    def diaSemana(self, valor):
        if valor not in self.DIAS_SEMANA:
            raise ValueError("Seleccione un día de lunes a sábado.")
        self.__diaSemana = valor

    @property
    def horaInicio(self):
        return self.__horaInicio

    @horaInicio.setter
    def horaInicio(self, valor):
        self.cambiarHoras(valor, self.__horaFin)

    @property
    def horaFin(self):
        return self.__horaFin

    @horaFin.setter
    def horaFin(self, valor):
        self.cambiarHoras(self.__horaInicio, valor)

    @property
    def jornada(self):
        return self.__jornada

    @jornada.setter
    def jornada(self, valor):
        if type(valor) != str or valor.strip() == "":
            raise ValueError("La jornada debe ser un texto no vacío.")
        self.__jornada = valor.strip()

    @property
    def duracion(self):
        return self.__horaFin - self.__horaInicio

    @staticmethod
    def validarHoras(horaInicio, horaFin):
        if type(horaInicio) != int or type(horaFin) != int:
            raise ValueError("Las horas deben ser enteras, por ejemplo 7 y 9.")
        if (horaInicio < FranjaHoraria.HORA_MIN or horaFin > FranjaHoraria.HORA_MAX
                or horaInicio >= horaFin):
            raise ValueError("Use horas entre 7 y 20, con inicio menor que fin.")

    @staticmethod
    def jornadaPara(hora):
        if hora < 13:
            return "Matutina"
        if hora < 18:
            return "Vespertina"
        return "Nocturna"

    def cambiarHoras(self, horaInicio, horaFin):
        # Valida primero para no dejar el intervalo a medio modificar.
        self.validarHoras(horaInicio, horaFin)
        self.__horaInicio = horaInicio
        self.__horaFin = horaFin

    def generarBloqueHorario(self):
        return f"{self.diaSemana} | {self.horaInicio}:00 - {self.horaFin}:00 | {self.jornada}"

    # El almuerzo (12:00 a 13:00) está reservado siempre
    def cruzaAlmuerzo(self):
        return self.horaInicio < self.ALMUERZO_FIN and self.ALMUERZO_INICIO < self.horaFin

    def cruzaConOtroHorario(self, otraFranja):
        if self.diaSemana != otraFranja.diaSemana:
            return False
        return self.horaInicio < otraFranja.horaFin and otraFranja.horaInicio < self.horaFin

    def a_diccionario(self):
        return {"diaSemana": self.diaSemana, "horaInicio": self.horaInicio,
                "horaFin": self.horaFin, "jornada": self.jornada}

    # Constructor alternativo: crea la franja desde el diccionario leído del JSON
    @classmethod
    def desde_diccionario(cls, datos):
        return cls(datos["diaSemana"], datos["horaInicio"], datos["horaFin"], datos.get("jornada"))
