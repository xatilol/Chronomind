from abc import ABC, abstractmethod

# Interfaz
# Principio de segregación de interfaces (ISP)
# Principio de inversión de dependencias (DIP)
# El sistema no sabe si los datos se guardan en JSON u otro medio
class IRepositorio(ABC):
    @abstractmethod
    def cargar(self):
        pass

    @abstractmethod
    def guardar(self, datos):
        pass


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Implementación de IRepositorio que guarda en un archivo JSON
class RepositorioJSON(IRepositorio):
    def __init__(self, gestorArchivos, nombreArchivo):
        self.__gestor = gestorArchivos  # inyección de dependencias
        self.__archivo = nombreArchivo

    def cargar(self):
        return self.__gestor.leer(self.__archivo)

    def guardar(self, datos):
        self.__gestor.escribir(self.__archivo, datos)
