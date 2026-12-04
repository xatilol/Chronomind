from tkinter import ttk

from ui import tema
from ui.base import FUENTE, Pantalla
from ui.monitor import Mosaico


# Herencia
# Polimorfismo
# Clase hija de Pantalla: menú principal con la franja de métricas y los accesos a cada módulo.
class PantallaMenu(Pantalla):
    OPCIONES = [
        ("Crear horario automático", "generar"),
        ("Ver y modificar horarios creados", "horarios"),
        ("Materias (horas, cupos, semestre)", "materias"),
        ("Docentes", "docentes"),
        ("Salones y laboratorios", "salones"),
        ("Paralelos", "paralelos"),
        ("Gestores académicos (usuarios)", "gestores"),
    ]
    # Cada tarjeta: (clave del resumen, título). El color del estado sale de los umbrales de __estado.
    MOSAICOS = [("horarios", "Horarios creados"), ("clases", "Clases programadas"),
                ("faltantes", "Horas por ubicar"), ("choques", "Choques"),
                ("docentes", "Docentes"), ("salonesActivos", "Salones activos")]

    # Polimorfismo
    # Método que sobrescribe el abstracto: dibuja las tarjetas de métricas, los botones y los avisos.
    def construir(self):
        self.titulo("Menú principal", f"Sesión: {self.fachada.gestor.nombre} ({self.fachada.gestor.usuario})")
        franja = ttk.Frame(self.marco)
        franja.pack(fill="x", pady=(0, 14))
        self.mosaicos = {}
        for i, (clave, titulo) in enumerate(self.MOSAICOS):
            mosaico = Mosaico(franja, titulo)
            mosaico.grid(row=0, column=i, sticky="nsew", padx=4)
            franja.columnconfigure(i, weight=1, uniform="mosaico")
            self.mosaicos[clave] = mosaico
        caja = ttk.Frame(self.marco)
        caja.pack(pady=10)
        for i, (texto, destino) in enumerate(self.OPCIONES):
            ttk.Button(caja, text=texto, width=40,
                       command=lambda d=destino: self.app.mostrar(d)).grid(
                row=i // 2, column=i % 2, padx=10, pady=8, ipady=12)
        ttk.Button(self.marco, text="Cerrar sesión", command=self.cerrarSesion).pack(pady=10)
        avisos = self.fachada.avisosDeCarga()
        if avisos:
            ttk.Label(self.marco, foreground=tema.AMBAR, font=FUENTE, justify="left",
                      text="Al cargar los datos se omitió:\n" + "\n".join(avisos[:5])).pack(pady=10)
        self.alActualizarMetricas(self.fachada.resumenOperativo())

    # Método privado que decide el estado de una tarjeta según umbrales: 0 faltantes = OK, 0 choques = OK.
    @staticmethod
    def __estado(clave, valor):
        if clave == "faltantes":
            return "ok" if valor == 0 else "atencion"
        if clave == "choques":
            return "ok" if valor == 0 else "critico"
        return "neutro"

    # Polimorfismo
    # Método que sobrescribe el de Pantalla: cambia los números de las tarjetas en su lugar.
    def alActualizarMetricas(self, datos):
        for clave, mosaico in self.mosaicos.items():
            mosaico.actualizar(datos[clave], self.__estado(clave, datos[clave]))

    # Método que cierra la sesión y vuelve al login.
    def cerrarSesion(self):
        self.fachada.cerrarSesion()
        self.app.mostrar("login")
