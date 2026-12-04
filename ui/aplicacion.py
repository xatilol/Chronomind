from tkinter import ttk

from ui import tema
from ui.docentes import PantallaDocentes
from ui.editor import PantallaEditor
from ui.generar import PantallaGenerar
from ui.gestores import PantallaGestores
from ui.horarios import PantallaHorarios
from ui.login import PantallaLogin
from ui.materias import PantallaMaterias
from ui.menu import PantallaMenu
from ui.monitor import BannerIncidente, EncabezadoVivo
from ui.paralelos import PantallaParalelos
from ui.salones import PantallaSalones

# Segundos entre cada actualización automática (en segundo plano) del banner y las métricas.
INTERVALO_S = 5

PANTALLAS = {
    "login": PantallaLogin, "menu": PantallaMenu, "materias": PantallaMaterias,
    "docentes": PantallaDocentes, "salones": PantallaSalones, "paralelos": PantallaParalelos,
    "generar": PantallaGenerar, "gestores": PantallaGestores, "horarios": PantallaHorarios, "editor": PantallaEditor,
}


# Inyección de dependencias
# Ventana principal: cambia de pantalla y refresca las métricas cada INTERVALO_S segundos
class Aplicacion:
    def __init__(self, ventana, fachada):
        self.ventana = ventana
        self.fachada = fachada
        self.__marco = None
        self.__pantalla = None
        self.__choquesPrevios = 0
        self.__bannerVisible = False
        ventana.title("Chronomind · Gestión de horarios FCVT")
        ventana.geometry("1260x800")
        self.__maximizar(ventana)
        ventana.minsize(1100, 720)
        tema.aplicar(ventana)
        self.__encabezado = EncabezadoVivo(ventana)
        self.__encabezado.pack(fill="x")
        self.__banner = BannerIncidente(ventana)
        self.mostrar("login")
        self.__ciclo()

    @staticmethod
    def __maximizar(ventana):
        try:
            ventana.state("zoomed")  # Windows
        except Exception:
            try:
                ventana.attributes("-zoomed", True)  # Linux
            except Exception:
                pass

    def mostrar(self, nombre, **opciones):
        if self.__marco is not None:
            self.__marco.destroy()
        self.__marco = ttk.Frame(self.ventana, padding=16)
        self.__marco.pack(fill="both", expand=True)
        self.__pantalla = PANTALLAS[nombre](self, self.__marco, self.fachada, **opciones)
        self.__pantalla.construir()
        self.__aplicarResumen()

    def __ciclo(self):
        # PUNTO DE CONEXIÓN WebSocket/SSE: aquí se reemplazaría la lectura local por los mensajes del servidor
        # (cada mensaje debería terminar llamando a self.__aplicarResumen con los datos recibidos).
        self.__aplicarResumen()
        self.ventana.after(INTERVALO_S * 1000, self.__ciclo)

    def __aplicarResumen(self):
        gestor = self.fachada.gestor
        self.__encabezado.establecerSesion(f"Sesión: {gestor.usuario}" if gestor else "Sin sesión")
        if gestor is None:
            self.__ocultarBanner()
            return
        datos = self.fachada.resumenOperativo()
        choques = datos["choques"]
        if choques > 0:
            self.__banner.configurar(f"{choques} choque(s) de horario detectado(s).", self.__investigar)
            if not self.__bannerVisible:
                self.__banner.pack(fill="x", after=self.__encabezado)  # fijo arriba de todo el contenido
                self.__bannerVisible = True
            if choques > self.__choquesPrevios:
                self.ventana.bell()  # aviso sonoro una sola vez por cada incidente nuevo
        else:
            self.__ocultarBanner()
        self.__choquesPrevios = choques
        if self.__pantalla is not None:
            self.__pantalla.alActualizarMetricas(datos)

    def __ocultarBanner(self):
        if self.__bannerVisible:
            self.__banner.pack_forget()
            self.__bannerVisible = False

    def __investigar(self):
        self.mostrar("horarios")
