from dominio.gestor_academico import GestorAcademico


class ServicioAutenticacion:
    USUARIO_INICIAL = "gestor@uleam"
    CLAVE_INICIAL = "12345"

    def __init__(self, repositorio):
        self.__repositorio = repositorio
        self.__gestores = []
        self.__cargar()

    def __cargar(self):
        for d in self.__repositorio.cargar():
            if isinstance(d, dict) and {"usuario", "nombre", "claveHash"} <= d.keys():
                self.__gestores.append(GestorAcademico(d["usuario"], d["nombre"], d["claveHash"]))
        if not self.__gestores:
            self.__gestores.append(GestorAcademico.crear(self.USUARIO_INICIAL, "Gestor Académico",
                                                         self.CLAVE_INICIAL))
            self.__guardar()

    def __guardar(self):
        self.__repositorio.guardar([g.a_diccionario() for g in self.__gestores])

    @property
    def gestores(self):
        return self.__gestores.copy()

    def autenticar(self, usuario, clave):
        usuario = (usuario or "").strip().lower()
        for gestor in self.__gestores:
            if gestor.usuario == usuario and gestor.verificarClave(clave or ""):
                return gestor
        return None

    def __buscar(self, usuario):
        return next((g for g in self.__gestores if g.usuario == usuario.strip().lower()), None)

    def agregar(self, usuario, nombre, clave):
        if self.__buscar(usuario or "") is not None:
            raise ValueError("Ya existe un gestor con ese usuario.")
        self.__gestores.append(GestorAcademico.crear(usuario, nombre, clave))
        self.__guardar()

    def cambiarClave(self, gestor, nueva):
        gestor.cambiarClave(nueva)
        self.__guardar()

    def cambiarUsuario(self, gestor, nuevoUsuario):
        otro = self.__buscar(nuevoUsuario or "")
        if otro is not None and otro is not gestor:
            raise ValueError("Ya existe un gestor con ese usuario.")
        gestor.usuario = nuevoUsuario
        self.__guardar()

    def eliminar(self, gestor):
        if len(self.__gestores) <= 1:
            raise ValueError("Debe quedar al menos un gestor académico.")
        self.__gestores.remove(gestor)
        self.__guardar()
