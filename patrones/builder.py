from dominio.horario_completo import HorarioCompleto


# Patrón creacional: Builder
# Clase Builder: arma un horario paso a paso y lo valida al construirlo.
class HorarioBuilder:
    """Builder: arma un HorarioCompleto paso a paso y valida al construir."""

    # Constructor
    # Constructor: crea el almacén de datos del horario.
    def __init__(self):
        self.__datos = {}

    # Patrón creacional: Builder
    # Paso del Builder: indica el código del horario.
    def conId(self, idHorario):
        self.__datos["idHorario"] = idHorario
        return self

    # Patrón creacional: Builder
    # Paso del Builder: indica el período académico.
    def conPeriodo(self, periodo):
        self.__datos["periodo"] = periodo
        return self

    # Patrón creacional: Builder
    # Paso del Builder: indica la carrera.
    def conCarrera(self, carrera):
        self.__datos["carrera"] = carrera
        return self

    # Patrón creacional: Builder
    # Paso del Builder: indica el nivel (semestre).
    def conNivel(self, nivel):
        self.__datos["nivel"] = nivel
        return self

    # Patrón creacional: Builder
    # Paso del Builder: indica el paralelo.
    def conParalelo(self, paralelo):
        self.__datos["paralelo"] = paralelo
        return self

    # Patrón creacional: Builder
    # Método final del Builder: comprueba que no falte nada y crea el horario.
    def construir(self):
        faltan = [c for c in ("idHorario", "periodo", "carrera", "nivel", "paralelo")
                  if c not in self.__datos]
        if faltan:
            raise ValueError("Falta indicar para el horario: " + ", ".join(faltan))
        return HorarioCompleto(self.__datos["idHorario"], self.__datos["periodo"], self.__datos["nivel"], self.__datos["carrera"], self.__datos["paralelo"])
