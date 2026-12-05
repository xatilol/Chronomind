from abc import ABC, abstractmethod

from dominio.franja_horaria import FranjaHoraria


# Clase abstracta
# Patrón de comportamiento: Strategy
# SOLID - O: abierto a extensión, cerrado a modificación
# Clase abstracta del patrón Strategy: define cómo se reparten las horas de una materia.
class EstrategiaDistribucion(ABC):
    """Strategy: cómo se reparten las horas semanales de una asignatura."""

    nombre = ""
    MAX_BLOQUE = 2

    # Método que divide las horas semanales en bloques lo más parejos posible.
    def dividir(self, horas):
        """Divide las horas semanales en bloques lo más parejos posible."""
        cantidad = -(-horas // self.MAX_BLOQUE)
        base, extra = divmod(horas, cantidad)
        return [base + 1 if i < extra else base for i in range(cantidad)]

    # Clase abstracta
    # Polimorfismo
    # Método abstracto: cada estrategia decide en qué orden probar los días.
    @abstractmethod
    def ordenDias(self, indiceBloque, dias):
        pass

    # Método que devuelve las horas de inicio posibles para un bloque.
    def ordenHoras(self, duracion):
        return range(FranjaHoraria.HORA_MIN, FranjaHoraria.HORA_MAX - duracion + 1)


# Herencia
# Patrón de comportamiento: Strategy
# Estrategia concreta: bloques de 2 horas repartidos en varios días.
class DistribucionEquilibrada(EstrategiaDistribucion):
    """Bloques de 2 horas repartidos en distintos días de la semana."""
    nombre = "Equilibrada (bloques de 2 h en varios días)"
    MAX_BLOQUE = 2

    # Polimorfismo
    # Método que implementa el abstracto: rota los días para repartir la carga.
    def ordenDias(self, indiceBloque, dias):
        dias = list(dias)
        inicio = (indiceBloque * 2) % len(dias)
        return dias[inicio:] + dias[:inicio]


# Herencia
# Patrón de comportamiento: Strategy
# Estrategia concreta: pocos bloques largos, empezando por el lunes.
class DistribucionCompacta(EstrategiaDistribucion):
    """Pocos bloques largos (hasta 4 h), empezando por el lunes."""
    nombre = "Compacta (bloques largos, menos días)"
    MAX_BLOQUE = 4

    # Polimorfismo
    # Método que implementa el abstracto: usa los días en orden.
    def ordenDias(self, indiceBloque, dias):
        return list(dias)


ESTRATEGIAS = [DistribucionEquilibrada, DistribucionCompacta]
