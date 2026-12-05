from dominio.asignatura import RequisitoAulaTeorica, RequisitoLaboratorio, RequisitoVirtual
from dominio.laboratorio import Laboratorio
from dominio.salon import Aula


# Patrón creacional: Factory
# SOLID - O: abierto a extensión, cerrado a modificación
# Clase Factory: crea el salón correcto (aula o laboratorio) según su tipo.
class FabricaSalones:
    """Factory: crea el salón correcto según su tipo (abierta a nuevos tipos)."""

    __creadores = {
        "aula": lambda d: Aula(d["idSalon"], d["nombreSalon"], d["capacidad"], d.get("disponible", True)),
        "laboratorio": lambda d: Laboratorio(d["idSalon"], d["nombreSalon"], d["capacidad"],
                                             d["tiposEquipos"], d["cantidadEquipos"],
                                             d.get("disponible", True)),
    }

    # Patrón creacional: Factory
    # SOLID - O: abierto a extensión, cerrado a modificación
    # Método de clase que registra un tipo nuevo de salón sin modificar la fábrica.
    @classmethod
    def registrar(cls, tipo, creador):
        cls.__creadores[tipo] = creador

    # Patrón creacional: Factory
    # Polimorfismo
    # Método de clase que crea un salón a partir de un diccionario.
    @classmethod
    def crear(cls, datos):
        tipo = datos.get("tipo")
        if tipo not in cls.__creadores:
            raise ValueError(f"Tipo de salón desconocido: {tipo}")
        return cls.__creadores[tipo](datos)


# Patrón creacional: Factory
# Clase Factory: crea el requisito de espacio de una materia (aula, laboratorio o virtual).
class FabricaRequisitos:
    """Factory: crea el requisito de espacio de una asignatura."""

    # Patrón creacional: Factory
    # Polimorfismo
    # Método estático que crea el requisito a partir de un diccionario.
    @staticmethod
    def crear(datos):
        if datos is None or datos.get("tipo", "aula") == "aula":
            return RequisitoAulaTeorica()
        if datos["tipo"] == "virtual":
            return RequisitoVirtual()
        if datos["tipo"] == "laboratorio":
            return RequisitoLaboratorio(datos.get("equiposMinimos", 1), datos.get("tipoEquipo", ""))
        raise ValueError("Tipo de requisito desconocido.")
