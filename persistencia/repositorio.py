from abc import ABC, abstractmethod


# Interfaz
# SOLID - I: interfaz pequeña y específica
# SOLID - D: depende de abstracciones, no de clases concretas
# Interfaz de persistencia: el sistema no sabe si se guarda en JSON, SQL u otra cosa.
class IRepositorio(ABC):
    """Interfaz de persistencia: el resto del sistema no sabe que se usa JSON."""

    # Interfaz
    # Polimorfismo
    # Método abstracto para leer los datos guardados.
    @abstractmethod
    def cargar(self):
        pass

    # Interfaz
    # Polimorfismo
    # Método abstracto para guardar los datos.
    @abstractmethod
    def guardar(self, datos):
        pass


# Herencia
# Polimorfismo
# Clase que implementa IRepositorio guardando en un archivo JSON.
class RepositorioJSON(IRepositorio):
    # Constructor
    # Inyección de dependencias
    # Constructor: recibe el gestor de archivos y el nombre del archivo.
    def __init__(self, gestorArchivos, nombreArchivo):
        self.__gestor = gestorArchivos  # inyección de dependencias
        self.__archivo = nombreArchivo

    # Polimorfismo
    # Método que implementa IRepositorio: lee el archivo JSON.
    def cargar(self):
        return self.__gestor.leer(self.__archivo)

    # Polimorfismo
    # Método que implementa IRepositorio: escribe el archivo JSON.
    def guardar(self, datos):
        self.__gestor.escribir(self.__archivo, datos)
