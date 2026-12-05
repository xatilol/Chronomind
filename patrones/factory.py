from dominio.asignatura import RequisitoAulaTeorica, RequisitoLaboratorio, RequisitoVirtual
from dominio.laboratorio import Laboratorio
from dominio.salon import Aula


# Patrón Factory
# Principio abierto/cerrado (OCP)
# Crea aula o laboratorio según el tipo; registrar() permite añadir tipos sin modificar la fábrica
class FabricaSalones:
    __creadores = {
        "aula": lambda d: Aula(d["idSalon"], d["nombreSalon"], d["capacidad"], d.get("disponible", True)),
        "laboratorio": lambda d: Laboratorio(d["idSalon"], d["nombreSalon"], d["capacidad"],
                                             d["tiposEquipos"], d["cantidadEquipos"],
                                             d.get("disponible", True)),
    }

    @classmethod
    def registrar(cls, tipo, creador):
        cls.__creadores[tipo] = creador

    @classmethod
    def crear(cls, datos):
        tipo = datos.get("tipo")
        if tipo not in cls.__creadores:
            raise ValueError(f"Tipo de salón desconocido: {tipo}")
        return cls.__creadores[tipo](datos)


# Patrón Factory
# Crea el requisito de espacio (aula, laboratorio o virtual) desde un diccionario
class FabricaRequisitos:
    @staticmethod
    def crear(datos):
        if datos is None or datos.get("tipo", "aula") == "aula":
            return RequisitoAulaTeorica()
        if datos["tipo"] == "virtual":
            return RequisitoVirtual()
        if datos["tipo"] == "laboratorio":
            return RequisitoLaboratorio(datos.get("equiposMinimos", 1), datos.get("tipoEquipo", ""))
        raise ValueError("Tipo de requisito desconocido.")
