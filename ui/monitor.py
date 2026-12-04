import tkinter as tk
from collections import deque
from tkinter import ttk

from ui import tema

# Colores y texto de cada estado; el texto acompaña al color para no depender solo del color.
ESTADOS = {
    "neutro": (tema.AZUL, "", tema.TEXTO_SUAVE),
    "ok": (tema.VERDE, "", tema.VERDE),
    "atencion": (tema.AMBAR, "ATENCIÓN", tema.AMBAR),
    "critico": (tema.ROJO, "CRÍTICO", tema.ROJO_TEXTO),
}


# Herencia
# Punto de color que puede pulsar si el sistema permite animaciones
class PuntoEstado(tk.Canvas):
    def __init__(self, padre, color=tema.AZUL, fondo=tema.PANEL, tam=14, latir=False):
        super().__init__(padre, width=tam, height=tam, bg=fondo, highlightthickness=0)
        self.__anillo = self.create_oval(1, 1, tam - 1, tam - 1, outline=color, width=2, state="hidden")
        self.__punto = self.create_oval(4, 4, tam - 4, tam - 4, fill=color, outline=color)
        self.__visible = False
        self.__tarea = None
        if latir and tema.animaciones_permitidas():
            self.__latido()

    def establecer(self, color):
        self.itemconfigure(self.__punto, fill=color, outline=color)
        self.itemconfigure(self.__anillo, outline=color)

    def __latido(self):
        try:
            self.__visible = not self.__visible
            self.itemconfigure(self.__anillo, state="normal" if self.__visible else "hidden")
            self.__tarea = self.after(700, self.__latido)
        except tk.TclError:
            self.__tarea = None


# Herencia
# Minigráfico con los últimos valores
class Sparkline(tk.Canvas):
    def __init__(self, padre, color=tema.MORADO, ancho=150, alto=28, puntos=30):
        super().__init__(padre, width=ancho, height=alto, bg=tema.PANEL, highlightthickness=0)
        self.__ancho = ancho
        self.__alto = alto
        self.__valores = deque(maxlen=puntos)
        self.__linea = self.create_line(0, alto / 2, ancho, alto / 2, fill=color, width=2)

    # Solo cambia las coordenadas de la línea existente, sin redibujar
    def agregar(self, valor):
        self.__valores.append(valor)
        puntos = list(self.__valores) if len(self.__valores) > 1 else [valor, valor]
        minimo, maximo = min(puntos), max(puntos)
        coords = []
        for i, v in enumerate(puntos):
            x = 2 + i * (self.__ancho - 4) / (len(puntos) - 1)
            y = self.__alto / 2 if maximo == minimo else (self.__alto - 3) - (v - minimo) / (maximo - minimo) * (self.__alto - 6)
            coords += [x, y]
        self.coords(self.__linea, *coords)


# Herencia
# Tarjeta de métrica: punto de estado, valor y minigráfico
class Mosaico(tk.Frame):
    def __init__(self, padre, titulo):
        super().__init__(padre, bg=tema.PANEL, highlightthickness=1, highlightbackground=tema.BORDE,
                         padx=10, pady=8)
        fila = tk.Frame(self, bg=tema.PANEL)
        fila.pack(fill="x")
        self.__punto = PuntoEstado(fila, tema.AZUL)
        self.__punto.pack(side="left")
        tk.Label(fila, text=titulo, bg=tema.PANEL, fg=tema.TEXTO_SUAVE, font=("Segoe UI", 9)).pack(
            side="left", padx=(6, 0))
        self.__estado = tk.Label(fila, text="", bg=tema.PANEL, fg=tema.TEXTO_SUAVE, font=("Segoe UI", 8, "bold"))
        self.__estado.pack(side="right")
        self.__valor = tk.Label(self, text="0", bg=tema.PANEL, fg=tema.TEXTO, font=tema.FUENTE_NUMERO, anchor="w")
        self.__valor.pack(fill="x")
        self.__grafico = Sparkline(self)
        self.__grafico.pack(fill="x")

    def actualizar(self, valor, estado="neutro"):
        color, texto, color_texto = ESTADOS[estado]
        self.__valor.config(text=str(valor))
        self.__punto.establecer(color)
        self.__estado.config(text=texto, fg=color_texto)
        self.__grafico.agregar(valor)


# Herencia
# Barra superior con el título y el usuario en sesión
class EncabezadoVivo(tk.Frame):
    def __init__(self, padre):
        super().__init__(padre, bg=tema.PANEL, highlightthickness=1, highlightbackground=tema.BORDE,
                         padx=14, pady=6)
        tk.Label(self, text="CHRONOMIND", bg=tema.PANEL, fg=tema.TEXTO, font=("Segoe UI", 12, "bold")).pack(side="left")
        self.__sesion = tk.Label(self, text="", bg=tema.PANEL, fg=tema.TEXTO_SUAVE, font=("Segoe UI", 9))
        self.__sesion.pack(side="right")

    def establecerSesion(self, texto):
        self.__sesion.config(text=texto)


# Herencia
# Banner fijo de incidente activo con el botón Investigar
class BannerIncidente(tk.Frame):
    def __init__(self, padre):
        super().__init__(padre, bg=tema.ROJO_FONDO, highlightthickness=2, highlightbackground=tema.ROJO,
                         padx=14, pady=6)
        tk.Label(self, text="INCIDENTE ACTIVO", bg=tema.ROJO_FONDO, fg=tema.TEXTO,
                 font=("Segoe UI", 10, "bold")).pack(side="left")
        self.__detalle = tk.Label(self, text="", bg=tema.ROJO_FONDO, fg=tema.TEXTO, font=("Segoe UI", 10))
        self.__detalle.pack(side="left", padx=12)
        self.__boton = ttk.Button(self, text="Investigar", style="Enlace.TButton")
        self.__boton.pack(side="right")

    def configurar(self, detalle, alInvestigar):
        self.__detalle.config(text=detalle)
        self.__boton.config(command=alInvestigar)
