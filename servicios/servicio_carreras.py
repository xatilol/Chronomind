import unicodedata

from dominio.asignatura import Asignatura
from dominio.carrera import Carrera
from patrones.factory import FabricaRequisitos
from servicios.contratos import IServicioCarreras


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Gestiona carreras, mallas, materias y sábados; persiste en carreras.json
class ServicioCarreras(IServicioCarreras):
    def __init__(self, repositorio):
        self.__repositorio = repositorio  # IRepositorio inyectado
        self.__carreras = []
        self.__cargar()

    # Lee carreras.json y reconstruye carreras, materias y sábados
    def __cargar(self):
        for d in self.__repositorio.cargar():
            carrera = Carrera(d["nombre"])
            malla = carrera.mostrarMallaCurricular()
            for n in d.get("sabados", []):
                malla.permitirSabado(n, True)
            for nivel, lista in d.get("niveles", {}).items():
                for a in lista:
                    malla.agregarAsignaturasNivel(int(nivel), Asignatura(
                        a["idAsignatura"], a["nombreAsignatura"], a["horasSemestre"],
                        FabricaRequisitos.crear(a.get("requisito")), a.get("cupos", 35)))
            self.__carreras.append(carrera)

    def __guardar(self):
        self.__repositorio.guardar([c.a_diccionario() for c in self.__carreras])

    def carreras(self):
        return self.__carreras.copy()

    def buscarCarrera(self, nombre):
        return next((c for c in self.__carreras if c.nombre == nombre), None)

    def __siguienteId(self, carrera, nivel):
        sigla = "".join(c for c in unicodedata.normalize("NFKD", carrera.nombre.split()[0])
                        if c.isascii() and c.isalpha()).upper()[:3] or "ASG"
        usados = {a.idAsignatura for a in carrera.mostrarMallaCurricular().todasLasAsignaturas()}
        n = 1
        while f"{sigla}-{nivel}-{n:02d}" in usados:
            n += 1
        return f"{sigla}-{nivel}-{n:02d}"

    # Sin materia crea una nueva; con una existente la modifica
    def guardarMateria(self, carrera, nivel, nombre, horasSemestre, cupos, modalidad,
                       equipos, tipoEquipo, asignatura=None):
        datos = {"tipo": modalidad}
        if modalidad == "laboratorio":
            datos.update({"equiposMinimos": equipos, "tipoEquipo": tipoEquipo})
        requisito = FabricaRequisitos.crear(datos)
        if asignatura is None:
            asignatura = Asignatura(self.__siguienteId(carrera, nivel), nombre, horasSemestre, requisito, cupos)
            carrera.mostrarMallaCurricular().agregarAsignaturasNivel(nivel, asignatura)
        else:
            asignatura.nombreAsignatura = nombre
            asignatura.horasSemestre = horasSemestre
            asignatura.cupos = cupos
            asignatura.requisito_espacio = requisito
        self.__guardar()
        return asignatura

    def eliminarAsignatura(self, carrera, asignatura):
        carrera.mostrarMallaCurricular().quitarAsignatura(asignatura.idAsignatura)
        self.__guardar()

    def definirSabado(self, carrera, nivel, valor):
        carrera.mostrarMallaCurricular().permitirSabado(nivel, valor)
        self.__guardar()
