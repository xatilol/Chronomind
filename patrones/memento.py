from abc import ABC, abstractmethod


# Interfaz
# Patrón de comportamiento: Observer
# SOLID - I: interfaz pequeña y específica
# Interfaz del patrón Observer: quien quiera enterarse de cambios implementa actualizar().
class Observador(ABC):
    """Interfaz del patrón Observer."""

    # Interfaz
    # Polimorfismo
    # Método abstracto que se ejecuta cuando el sujeto avisa de un cambio.
    @abstractmethod
    def actualizar(self, evento, datos):
        pass


# Patrón de comportamiento: Observer
# Clase observable: guarda observadores y les avisa cuando algo cambia.
class Sujeto:
    """Sujeto observable: notifica a sus observadores cuando algo cambia."""

    # Constructor
    # Constructor: crea la lista de observadores vacía.
    def __init__(self):
        self.__observadores = []

    # Patrón de comportamiento: Observer
    # Método que añade un observador (sin repetirlo).
    def suscribir(self, observador):
        if not isinstance(observador, Observador):
            raise ValueError("Solo se pueden suscribir objetos Observador.")
        if observador not in self.__observadores:
            self.__observadores.append(observador)

    # Patrón de comportamiento: Observer
    # Método que quita un observador.
    def desuscribir(self, observador):
        if observador in self.__observadores:
            self.__observadores.remove(observador)

    # Patrón de comportamiento: Observer
    # Polimorfismo
    # Método que avisa a todos los observadores.
    def notificar(self, evento, datos=None):
        for observador in list(self.__observadores):
            observador.actualizar(evento, datos)
