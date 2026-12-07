# Patrón Memento
# Copia inmutable de las clases de un horario, para poder descartar cambios
class HorarioMemento:
    def __init__(self, materias):
        self.__materias = tuple(materias)

    @property
    def materias(self):
        return list(self.__materias)
    
