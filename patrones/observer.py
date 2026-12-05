from abc import ABC, abstractmethod


# Interfaz
# Patrón Observer
# Principio de segregación de interfaces (ISP)
# Quien quiera enterarse de los cambios implementa actualizar()
class Observador(ABC):
    @abstractmethod
    def actualizar(self, evento, datos):
        pass


# Patrón Observer
# Guarda observadores y les avisa cuando algo cambia
class Sujeto:
    def __init__(self):
        self.__observadores = []

    def suscribir(self, observador):
        if not isinstance(observador, Observador):
            raise ValueError("Solo se pueden suscribir objetos Observador.")
        if observador not in self.__observadores:
            self.__observadores.append(observador)

    def desuscribir(self, observador):
        if observador in self.__observadores:
            self.__observadores.remove(observador)

    def notificar(self, evento, datos=None):
        for observador in list(self.__observadores):
            observador.actualizar(evento, datos)
