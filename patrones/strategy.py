from abc import ABC, abstractmethod

from dominio.franja_horaria import FranjaHoraria


# Clase abstracta
# Patrón Strategy
# Principio abierto/cerrado (OCP)
# Define cómo se reparten las horas semanales de una materia
class EstrategiaDistribucion(ABC):
    nombre = ""
    MAX_BLOQUE = 2

    def dividir(self, horas):
        cantidad = -(-horas // self.MAX_BLOQUE)
        base, extra = divmod(horas, cantidad)
        return [base + 1 if i < extra else base for i in range(cantidad)]

    @abstractmethod
    def ordenDias(self, indiceBloque, dias):
        pass

    def ordenHoras(self, duracion):
        return range(FranjaHoraria.HORA_MIN, FranjaHoraria.HORA_MAX - duracion + 1)


# Herencia
# Polimorfismo
# Bloques de 2 horas repartidos en varios días
class DistribucionEquilibrada(EstrategiaDistribucion):
    nombre = "Equilibrada (bloques de 2 h en varios días)"
    MAX_BLOQUE = 2

    def ordenDias(self, indiceBloque, dias):
        dias = list(dias)
        inicio = (indiceBloque * 2) % len(dias)
        return dias[inicio:] + dias[:inicio]


# Herencia
# Polimorfismo
# Pocos bloques largos, empezando por el lunes
class DistribucionCompacta(EstrategiaDistribucion):
    nombre = "Compacta (bloques largos, menos días)"
    MAX_BLOQUE = 4

    def ordenDias(self, indiceBloque, dias):
        return list(dias)


ESTRATEGIAS = [DistribucionEquilibrada, DistribucionCompacta]
