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
# Clase principal de la interfaz: crea la ventana y cambia entre pantallas.
class Aplicacion:
    # Constructor
    # Inyección de dependencias
    # Constructor: recibe la ventana y la fachada, y abre el login.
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

    # Encapsulamiento
    # Método estático privado que abre la ventana maximizada.
    @staticmethod
    def __maximizar(ventana):
        """Abre la ventana a pantalla completa (maximizada, con la barra de tareas visible)."""
        try:
            ventana.state("zoomed")  # Windows
        except Exception:
            try:
                ventana.attributes("-zoomed", True)  # Linux
            except Exception:
                pass

    # Polimorfismo
    # Inyección de dependencias
    # Método que reemplaza la pantalla actual por otra, pasándole la fachada.
    def mostrar(self, nombre, **opciones):
        if self.__marco is not None:
            self.__marco.destroy()
        self.__marco = ttk.Frame(self.ventana, padding=16)
        self.__marco.pack(fill="both", expand=True)
        self.__pantalla = PANTALLAS[nombre](self, self.__marco, self.fachada, **opciones)
        self.__pantalla.construir()
        self.__aplicarResumen()

    # Método privado que se repite cada INTERVALO_S segundos para refrescar los datos en su lugar.
    def __ciclo(self):
        # PUNTO DE CONEXIÓN WebSocket/SSE: aquí se reemplazaría la lectura local por los mensajes del servidor
        # (cada mensaje debería terminar llamando a self.__aplicarResumen con los datos recibidos).
        self.__aplicarResumen()
        self.ventana.after(INTERVALO_S * 1000, self.__ciclo)

    # Método privado que lee el resumen, actualiza el encabezado, el banner de incidente y la pantalla visible.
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

    # Método privado que quita el banner de incidente si estaba visible.
    def __ocultarBanner(self):
        if self.__bannerVisible:
            self.__banner.pack_forget()
            self.__bannerVisible = False

    # Método privado que lleva a la lista de horarios, donde se pueden revisar y corregir los choques.
    def __investigar(self):
        self.mostrar("horarios")
