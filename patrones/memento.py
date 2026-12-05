# Patrón de comportamiento: Memento
# Encapsulamiento
# Clase memento: guarda una copia inmutable de las clases de un horario.
class HorarioMemento:
    """Memento: instantánea inmutable de las clases de un horario."""

    # Constructor
    # Constructor: guarda las clases recibidas como tupla.
    def __init__(self, materias):
        self.__materias = tuple(materias)

    # Encapsulamiento
    # Propiedad: devuelve las clases guardadas.
    @property
    def materias(self):
        return list(self.__materias)
