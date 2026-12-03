import json
import os
from pathlib import Path


# Patrón creacional: Singleton
# Encapsulamiento
# Clase Singleton: único punto de acceso a la carpeta Datos y a la lectura y escritura de JSON.
class GestorArchivos:
    """Singleton: único punto de acceso a la carpeta Datos y a la lectura/escritura de JSON."""

    __instancia = None

    # Constructor
    # Patrón creacional: Singleton
    # Constructor: crea la carpeta y bloquea una segunda instancia.
    def __init__(self, carpeta):
        if GestorArchivos.__instancia is not None:
            raise RuntimeError("GestorArchivos es un Singleton: use GestorArchivos.obtener().")
        self.__carpeta = Path(carpeta)
        self.__carpeta.mkdir(parents=True, exist_ok=True)

    # Patrón creacional: Singleton
    # Método de clase que devuelve la única instancia (la crea la primera vez).
    @classmethod
    def obtener(cls, carpeta=None):
        if cls.__instancia is None:
            if carpeta is None:
                raise ValueError("La primera vez debe indicar la carpeta de datos.")
            cls.__instancia = cls(carpeta)
        return cls.__instancia

    # Patrón creacional: Singleton
    # Método de clase que borra la instancia (solo se usa en pruebas).
    @classmethod
    def reiniciar(cls):
        cls.__instancia = None

    # Encapsulamiento
    # Propiedad: devuelve la carpeta de datos.
    @property
    def carpeta(self):
        return self.__carpeta

    # Método que indica si un archivo existe en la carpeta de datos.
    def existe(self, nombre):
        return (self.__carpeta / nombre).exists()

    # Método para leer un archivo JSON (devuelve lista vacía si no existe o está vacío).
    def leer(self, nombre, defecto=None):
        ruta = self.__carpeta / nombre
        if not ruta.exists():
            return [] if defecto is None else defecto
        texto = ruta.read_text(encoding="utf-8").strip()
        if texto == "":
            return [] if defecto is None else defecto
        try:
            return json.loads(texto)
        except json.JSONDecodeError as error:
            raise ValueError(f"El archivo {nombre} está dañado: {error}")

    # Método para guardar datos en un JSON de forma segura (archivo temporal y reemplazo).
    def escribir(self, nombre, datos):
        ruta = self.__carpeta / nombre
        temporal = ruta.with_suffix(".tmp")
        with temporal.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
            archivo.write("\n")
        os.replace(temporal, ruta)  # escritura atómica: no deja el JSON a medias
