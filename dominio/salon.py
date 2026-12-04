from abc import ABC, abstractmethod


# Interfaz
# Principio de segregación de interfaces (ISP)
# Contrato de todo espacio que se puede reservar
class IReservable(ABC):
    @abstractmethod
    def estaDisponible(self):
        pass

    @abstractmethod
    def validarCapacidad(self, cantidadEstudiantes):
        pass


# Clase abstracta
# Herencia
# Polimorfismo
# Principio de sustitución de Liskov (LSP)
# Encapsulamiento
# Base de Aula y Laboratorio; cada hija define su tipo y su descripción
class Salon(IReservable, ABC):
    def __init__(self, idSalon, nombreSalon, capacidad, disponible=True):
        if type(idSalon) != str or idSalon.strip() == "":
            raise ValueError("El código del salón no puede estar vacío.")
        self.__idSalon = idSalon.strip()
        self.nombreSalon = nombreSalon
        self.capacidad = capacidad
        self.disponible = disponible

    @property
    def idSalon(self):
        return self.__idSalon

    @property
    def nombreSalon(self):
        return self.__nombreSalon

    @nombreSalon.setter
    def nombreSalon(self, valor):
        if type(valor) != str or valor.strip() == "":
            raise ValueError("El nombre del salón no puede estar vacío.")
        self.__nombreSalon = valor.strip()

    @property
    def capacidad(self):
        return self.__capacidad

    @capacidad.setter
    def capacidad(self, valor):
        if type(valor) != int or valor <= 0:
            raise ValueError("La capacidad debe ser un entero positivo.")
        self.__capacidad = valor

    @property
    def disponible(self):
        return self.__disponible

    @disponible.setter
    def disponible(self, valor):
        self.__disponible = bool(valor)

    def estaDisponible(self):
        return self.__disponible

    def validarCapacidad(self, cantidadEstudiantes):
        if type(cantidadEstudiantes) != int or cantidadEstudiantes < 0:
            raise ValueError("La cantidad de estudiantes debe ser un entero no negativo.")
        return cantidadEstudiantes <= self.__capacidad

    def cumpleEquipos(self, cantidad, tipoEquipo=None):
        return False

    @property
    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def obtenerDescripcion(self):
        pass

    def a_diccionario(self):
        return {"tipo": self.tipo, "idSalon": self.idSalon, "nombreSalon": self.nombreSalon,
                "capacidad": self.capacidad, "disponible": self.disponible}


# Herencia
# Polimorfismo
# Aula convencional
class Aula(Salon):
    @property
    def tipo(self):
        return "aula"

    def obtenerDescripcion(self):
        return f"Aula {self.nombreSalon} (capacidad {self.capacidad})"
