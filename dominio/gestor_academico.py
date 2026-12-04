import hashlib
import hmac


# Encapsulamiento
# Usuario administrador; guarda la contraseña cifrada con SHA-256
class GestorAcademico:
    CLAVE_MIN = 4

    def __init__(self, usuario, nombre, claveHash):
        self.usuario = usuario
        self.nombre = nombre
        self.__claveHash = claveHash

    @property
    def usuario(self):
        return self.__usuario

    @usuario.setter
    def usuario(self, valor):
        if type(valor) != str or valor.strip() == "":
            raise ValueError("El usuario no puede estar vacío.")
        if " " in valor.strip():
            raise ValueError("El usuario no puede tener espacios.")
        self.__usuario = valor.strip().lower()

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if type(valor) != str or valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor.strip()

    @staticmethod
    def calcularHash(clave):
        return hashlib.sha256(clave.encode("utf-8")).hexdigest()

    # Constructor alternativo: valida y cifra la contraseña
    @classmethod
    def crear(cls, usuario, nombre, clave):
        cls.validarClave(clave)
        return cls(usuario, nombre, cls.calcularHash(clave))

    @classmethod
    def validarClave(cls, clave):
        if type(clave) != str or len(clave) < cls.CLAVE_MIN:
            raise ValueError(f"La contraseña debe tener al menos {cls.CLAVE_MIN} caracteres.")

    def verificarClave(self, clave):
        return hmac.compare_digest(self.__claveHash, self.calcularHash(clave))

    def cambiarClave(self, nueva):
        self.validarClave(nueva)
        self.__claveHash = self.calcularHash(nueva)

    def a_diccionario(self):
        return {"usuario": self.usuario, "nombre": self.nombre, "claveHash": self.__claveHash}
