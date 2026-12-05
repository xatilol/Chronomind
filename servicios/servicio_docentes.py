from dominio.docente import Docente
from servicios.contratos import IServicioCarreras, IServicioDocentes


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Gestiona los docentes; persiste en docentes.json
class ServicioDocentes(IServicioDocentes):
    def __init__(self, repositorio, carreras: IServicioCarreras):
        self.__repositorio = repositorio
        self.__carreras = carreras
        self.__docentes = []
        self.__avisos = []
        self.__cargar()

    # Lee docentes.json; omite con aviso los vínculos a materias que ya no existen
    def __cargar(self):
        for d in self.__repositorio.cargar():
            docente = Docente(d["idDocente"], d["nombreDocente"], d["apellidoDocente"],
                              d["tituloGraduado"], d.get("disponibilidad"))
            for v in d.get("asignaturas", []):
                carrera = self.__carreras.buscarCarrera(v["carrera"])
                asignatura = (carrera.mostrarMallaCurricular().buscarAsignatura(v["idAsignatura"])
                              if carrera else None)
                if asignatura is None:
                    self.__avisos.append(f"Docente {docente.nombreCompleto}: vínculo omitido ({v}).")
                    continue
                docente.vincularAsignatura(carrera, asignatura)
            self.__docentes.append(docente)

    def __guardar(self):
        self.__repositorio.guardar([d.a_diccionario() for d in self.__docentes])

    def avisosCarga(self):
        return self.__avisos.copy()

    def docentes(self):
        return self.__docentes.copy()

    def buscarDocente(self, idDocente):
        return next((d for d in self.__docentes if d.idDocente == idDocente), None)

    def docentesDe(self, carrera, asignatura):
        return [d for d in self.__docentes if d.imparte(carrera, asignatura)]

    def guardarDocente(self, cedula, nombre, apellido, titulo, disponibilidad, vinculos):
        existente = self.buscarDocente(cedula.strip())
        if existente is None:
            docente = Docente(cedula, nombre, apellido, titulo, disponibilidad)
            docente.reemplazarVinculos(vinculos)
            self.__docentes.append(docente)
        else:  # se modifica el mismo objeto para no romper los horarios que lo usan
            existente.nombreDocente = nombre
            existente.apellidoDocente = apellido
            existente.tituloGraduado = titulo
            existente.establecerDisponibilidad(disponibilidad)
            existente.reemplazarVinculos(vinculos)
        self.__guardar()

    def desvincularAsignatura(self, carrera, asignatura):
        for docente in self.__docentes:
            docente.desvincularAsignatura(carrera, asignatura)
        self.__guardar()

    def eliminarDocente(self, docente):
        self.__docentes.remove(docente)
        self.__guardar()
