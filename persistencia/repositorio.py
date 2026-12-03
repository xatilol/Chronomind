from abc import ABC, abstractmethod


class IRepositorio(ABC):
    """Interfaz de persistencia: el resto del sistema no sabe que se usa JSON."""

    @abstractmethod
    def cargar(self):
        pass

    @abstractmethod
    def guardar(self, datos):
        pass


class RepositorioJSON(IRepositorio):
    def __init__(self, gestorArchivos, nombreArchivo):
        self.__gestor = gestorArchivos  # inyección de dependencias
        self.__archivo = nombreArchivo

    def cargar(self):
        return self.__gestor.leer(self.__archivo)

    def guardar(self, datos):
        self.__gestor.escribir(self.__archivo, datos)
