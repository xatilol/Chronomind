import sys
from tkinter import ttk

# Paleta "Monitoreo en tiempo real": fondo azul noche, texto blanco y acentos de estado.
FONDO = "#0F172A"
PANEL = "#1E293B"
PANEL2 = "#334155"
BORDE = "#334155"
TEXTO = "#FFFFFF"
TEXTO_SUAVE = "#CBD5E1"
VERDE = "#22C55E"
ROJO = "#EF4444"
AMBAR = "#F59E0B"
AZUL = "#3B82F6"
MORADO = "#8B5CF6"
# Variantes para cumplir contraste AA: el rojo puro solo se usa en fondos y bordes; el texto usa uno más claro.
ROJO_TEXTO = "#F87171"
ROJO_FONDO = "#7F1D1D"
SELECCION = "#1D4ED8"
FUENTE_NUMERO = ("Consolas", 22, "bold")


# Función que indica si el sistema permite animaciones (equivale a prefers-reduced-motion en Windows).
def animaciones_permitidas():
    if sys.platform.startswith("win"):
        try:
            import ctypes
            activo = ctypes.c_int(1)
            # 0x1042 = SPI_GETCLIENTAREAANIMATION: 0 significa que el usuario pidió reducir el movimiento.
            if ctypes.windll.user32.SystemParametersInfoW(0x1042, 0, ctypes.byref(activo), 0):
                return bool(activo.value)
        except Exception:
            pass
    return True


# Función que aplica el tema oscuro a la ventana y a todos los widgets ttk.
def aplicar(ventana):
    ventana.configure(bg=FONDO)
    e = ttk.Style()
    e.theme_use("clam")
    e.configure(".", background=FONDO, foreground=TEXTO, fieldbackground=PANEL, bordercolor=BORDE,
                lightcolor=BORDE, darkcolor=BORDE, troughcolor=FONDO, focuscolor=VERDE, insertcolor=TEXTO,
                font=("Segoe UI", 10))
    e.configure("TFrame", background=FONDO)
    e.configure("TLabel", background=FONDO, foreground=TEXTO)
    e.configure("Suave.TLabel", foreground=TEXTO_SUAVE)
    e.configure("TLabelframe", background=FONDO, bordercolor=BORDE)
    e.configure("TLabelframe.Label", background=FONDO, foreground=TEXTO_SUAVE, font=("Segoe UI", 10, "bold"))
    # Botones: normal, de acento (verde con texto oscuro), de peligro y de enlace (para el banner).
    e.configure("TButton", background=PANEL2, foreground=TEXTO, bordercolor=BORDE, padding=(10, 5),
                focusthickness=2, focuscolor=VERDE)
    e.map("TButton", background=[("active", "#475569"), ("pressed", "#475569")],
          bordercolor=[("focus", VERDE)])
    e.configure("Acento.TButton", background=VERDE, foreground=FONDO, bordercolor=VERDE,
                font=("Segoe UI", 10, "bold"))
    e.map("Acento.TButton", background=[("active", "#4ADE80"), ("pressed", "#4ADE80")],
          bordercolor=[("focus", TEXTO)])
    e.configure("Peligro.TButton", background=ROJO_FONDO, foreground=TEXTO, bordercolor=ROJO)
    e.map("Peligro.TButton", background=[("active", "#991B1B"), ("pressed", "#991B1B")],
          bordercolor=[("focus", TEXTO)])
    e.configure("Enlace.TButton", background=ROJO_FONDO, foreground=TEXTO, bordercolor=TEXTO,
                font=("Segoe UI", 10, "bold underline"))
    e.map("Enlace.TButton", background=[("active", "#991B1B"), ("pressed", "#991B1B")])
    # Campos de texto, listas y selectores: el foco se marca con borde verde.
    for nombre in ("TEntry", "TSpinbox", "TCombobox"):
        e.configure(nombre, fieldbackground=PANEL, foreground=TEXTO, insertcolor=TEXTO, bordercolor=BORDE,
                    arrowcolor=TEXTO, background=PANEL2, padding=4, selectbackground=PANEL,
                    selectforeground=TEXTO)
        e.map(nombre, bordercolor=[("focus", VERDE)], lightcolor=[("focus", VERDE)],
              fieldbackground=[("readonly", PANEL)], foreground=[("readonly", TEXTO)],
              selectbackground=[("readonly", PANEL)], selectforeground=[("readonly", TEXTO)])
    e.configure("TCheckbutton", background=FONDO, foreground=TEXTO, indicatorbackground=PANEL,
                indicatorforeground=FONDO)
    e.map("TCheckbutton", background=[("active", FONDO)], indicatorcolor=[("selected", VERDE), ("!selected", PANEL)])
    # Tablas
    e.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=TEXTO, rowheight=24,
                bordercolor=BORDE)
    e.map("Treeview", background=[("selected", SELECCION)], foreground=[("selected", TEXTO)])
    e.configure("Treeview.Heading", background=PANEL2, foreground=TEXTO, font=("Segoe UI", 9, "bold"),
                relief="flat")
    e.map("Treeview.Heading", background=[("active", "#475569")])
    e.configure("TScrollbar", background=PANEL2, troughcolor=FONDO, arrowcolor=TEXTO, bordercolor=BORDE)
    # Widgets clásicos de tk (listas y cuadros de texto): se colorean por opciones globales.
    for patron, valor in (("*Listbox.background", PANEL), ("*Listbox.foreground", TEXTO),
                          ("*Listbox.selectBackground", SELECCION), ("*Listbox.selectForeground", TEXTO),
                          ("*Listbox.highlightBackground", BORDE), ("*Listbox.highlightColor", VERDE),
                          ("*Listbox.relief", "flat"), ("*Text.background", "#020617"),
                          ("*Text.foreground", "#E2E8F0"), ("*Text.insertBackground", TEXTO),
                          ("*Text.selectBackground", SELECCION), ("*Text.highlightBackground", BORDE),
                          ("*Text.highlightColor", VERDE), ("*Text.relief", "flat")):
        ventana.option_add(patron, valor)
