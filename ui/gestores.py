from tkinter import messagebox, ttk

from ui.base import FUENTE, Pantalla, TablaObjetos


# Herencia
# Polimorfismo
# Clase hija de Pantalla: gestión de gestores académicos (usuarios).
class PantallaGestores(Pantalla):
    # Polimorfismo
    # Método que sobrescribe el abstracto: dibuja la tabla y los formularios de gestores.
    def construir(self):
        self.titulo("Gestores académicos", "Usuarios que pueden iniciar sesión en Chronomind.")
        self.tabla = TablaObjetos(self.marco, [("Usuario", 260), ("Nombre", 260), ("Sesión", 120)], alto=8)
        self.tabla.pack(fill="x")
        self.tabla.alSeleccionar(self.alElegir)

        nuevo = ttk.LabelFrame(self.marco, text=" Añadir gestor ", padding=10)
        nuevo.pack(fill="x", pady=(12, 6))
        self.entradaUsuario = self.campo(nuevo, "Usuario", 0, 30)
        self.entradaNombre = self.campo(nuevo, "Nombre", 1, 30)
        self.entradaClave = self.campo(nuevo, "Contraseña", 2, 30)
        self.entradaClave.config(show="*")
        ttk.Button(nuevo, style="Acento.TButton", text="Añadir gestor", command=self.anadir).grid(row=3, column=1, sticky="e", pady=6)

        edicion = ttk.LabelFrame(self.marco, text=" Modificar el gestor seleccionado ", padding=10)
        edicion.pack(fill="x", pady=6)
        self.etiquetaElegido = ttk.Label(edicion, text="Seleccione un gestor de la tabla.", font=FUENTE)
        self.etiquetaElegido.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 6))
        self.entradaNuevoUsuario = self.campo(edicion, "Nuevo usuario", 1, 30)
        ttk.Button(edicion, text="Cambiar usuario", command=self.cambiarUsuario).grid(row=1, column=2, padx=8)
        self.entradaActual = self.campo(edicion, "Contraseña actual (solo si es la suya)", 2, 30)
        self.entradaActual.config(show="*")
        self.entradaNuevaClave = self.campo(edicion, "Nueva contraseña", 3, 30)
        self.entradaNuevaClave.config(show="*")
        ttk.Button(edicion, text="Cambiar contraseña", command=self.cambiarClave).grid(row=3, column=2, padx=8)

        botones = ttk.Frame(self.marco)
        botones.pack(fill="x", pady=8)
        ttk.Button(botones, text="Volver al menú", command=self.volverAlMenu).pack(side="left")
        ttk.Button(botones, style="Peligro.TButton", text="Eliminar gestor seleccionado", command=self.eliminar).pack(side="right")
        self.recargar()

    # Método que recarga la tabla de gestores.
    def recargar(self):
        actual = self.fachada.gestor
        self.tabla.cargar(self.fachada.gestores(),
                          lambda g: (g.usuario, g.nombre, "Activa" if g is actual else ""))

    # Método que devuelve el gestor elegido o avisa si no hay.
    def elegido(self):
        g = self.tabla.seleccionado()
        if g is None:
            messagebox.showinfo("Elija un gestor", "Seleccione un gestor de la tabla.")
        return g

    # Método que muestra qué gestor está seleccionado.
    def alElegir(self):
        g = self.tabla.seleccionado()
        if g is not None:
            self.etiquetaElegido.config(text=f"Seleccionado: {g.usuario} ({g.nombre})")

    # Método que vacía los campos de texto indicados.
    def limpiar(self, *entradas):
        for e in entradas:
            e.delete(0, "end")

    # Método que añade un gestor.
    def anadir(self):
        # Función interna: ejecuta la operación y muestra los errores de validación.
        def accion():
            self.fachada.agregarGestor(self.entradaUsuario.get(), self.entradaNombre.get(), self.entradaClave.get())
            self.limpiar(self.entradaUsuario, self.entradaNombre, self.entradaClave)
            self.recargar()
        self.intentar(accion)

    # Método que cambia el usuario del gestor elegido.
    def cambiarUsuario(self):
        g = self.elegido()
        if g is None:
            return

        # Función interna: ejecuta la operación y muestra los errores de validación.
        def accion():
            self.fachada.cambiarUsuario(g, self.entradaNuevoUsuario.get())
            self.limpiar(self.entradaNuevoUsuario)
            self.recargar()
            self.alElegir()
            messagebox.showinfo("Listo", "Usuario actualizado.")
        self.intentar(accion)

    # Método que cambia la contraseña del gestor elegido.
    def cambiarClave(self):
        g = self.elegido()
        if g is None:
            return

        # Función interna: ejecuta la operación y muestra los errores de validación.
        def accion():
            self.fachada.cambiarClave(g, self.entradaNuevaClave.get(), self.entradaActual.get())
            self.limpiar(self.entradaActual, self.entradaNuevaClave)
            messagebox.showinfo("Listo", "Contraseña actualizada.")
        self.intentar(accion)

    # Método que elimina el gestor elegido.
    def eliminar(self):
        g = self.elegido()
        if g is not None and messagebox.askyesno("Eliminar", f"¿Eliminar al gestor {g.usuario}?"):
            self.intentar(lambda: (self.fachada.eliminarGestor(g), self.recargar()))
