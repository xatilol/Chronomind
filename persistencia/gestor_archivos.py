import json
import os
from pathlib import Path


# Patrón Singleton
# Único acceso a la carpeta Datos; lee y escribe los JSON
class GestorArchivos:
    __instancia = None

    def __init__(self, carpeta):
        if GestorArchivos.__instancia is not None:
            raise RuntimeError("GestorArchivos es un Singleton: use GestorArchivos.obtener().")
        self.__carpeta = Path(carpeta)
        self.__carpeta.mkdir(parents=True, exist_ok=True)

    @classmethod
    def obtener(cls, carpeta=None):
        if cls.__instancia is None:
            if carpeta is None:
                raise ValueError("La primera vez debe indicar la carpeta de datos.")
            cls.__instancia = cls(carpeta)
        return cls.__instancia

    @classmethod
    def reiniciar(cls):
        cls.__instancia = None

    @property
    def carpeta(self):
        return self.__carpeta

    def existe(self, nombre):
        return (self.__carpeta / nombre).exists()

    # Un archivo ausente o vacío se interpreta como lista vacía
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

    # Escribe en un archivo temporal y lo reemplaza, para no dejar el JSON a medias
    def escribir(self, nombre, datos):
        ruta = self.__carpeta / nombre
        temporal = ruta.with_suffix(".tmp")
        with temporal.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
            archivo.write("\n")
        os.replace(temporal, ruta)  # escritura atómica: no deja el JSON a medias

