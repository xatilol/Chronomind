"""Chronomind: único punto de entrada del proyecto.  Ejecutar:  python main.py"""
from pathlib import Path

from patrones.builder import HorarioBuilder
from patrones.strategy import ESTRATEGIAS
from persistencia.gestor_archivos import GestorArchivos
from persistencia.repositorio import RepositorioJSON
from servicios.autenticacion import ServicioAutenticacion
from servicios.fachada import FachadaChronomind
from servicios.generador import GeneradorHorarios
from servicios.integridad import ReglasIntegridad
from servicios.observadores import ObservadorHorasDocente, RegistroActividad
from servicios.servicio_carreras import ServicioCarreras
from servicios.servicio_docentes import ServicioDocentes
from servicios.servicio_horarios import ServicioHorarios
from servicios.servicio_paralelos import ServicioParalelos
from servicios.servicio_salones import ServicioSalones


# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Único lugar donde se crean los objetos concretos y se conectan entre sí
def construir_fachada(carpeta=None):
    archivos = GestorArchivos.obtener(carpeta or Path(__file__).resolve().parent / "Datos")

    def repo(nombre):
        return RepositorioJSON(archivos, nombre)

    carreras = ServicioCarreras(repo("carreras.json"))
    docentes = ServicioDocentes(repo("docentes.json"), carreras)
    salones = ServicioSalones(repo("salones.json"))
    paralelos = ServicioParalelos(repo("paralelos.json"), carreras)
    registro = RegistroActividad()
    horarios = ServicioHorarios(repo("horarios_completos.json"), carreras, docentes, salones, paralelos,
                                [ObservadorHorasDocente(), registro], HorarioBuilder)
    generador = GeneradorHorarios(horarios, docentes, salones, paralelos, [e() for e in ESTRATEGIAS])
    return FachadaChronomind(ServicioAutenticacion(repo("gestores_academicos.json")), carreras, docentes,
                             salones, paralelos, horarios, generador, ReglasIntegridad(horarios), registro)


if __name__ == "__main__":
    import tkinter as tk
    from ui.aplicacion import Aplicacion

    ventana = tk.Tk()
    Aplicacion(ventana, construir_fachada())
    ventana.mainloop()

