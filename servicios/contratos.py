from abc import ABC, abstractmethod


# Interfaz
# Principio de segregación de interfaces (ISP)
# Gestión de carreras, mallas y materias
class IServicioCarreras(ABC):
    @abstractmethod
    def carreras(self):
        pass

    @abstractmethod
    def buscarCarrera(self, nombre):
        pass

    @abstractmethod
    def guardarMateria(self, carrera, nivel, nombre, horasSemestre, cupos, modalidad,
                       equipos, tipoEquipo, asignatura=None):
        pass

    @abstractmethod
    def eliminarAsignatura(self, carrera, asignatura):
        pass

    @abstractmethod
    def definirSabado(self, carrera, nivel, valor):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Gestión de docentes
class IServicioDocentes(ABC):
    @abstractmethod
    def docentes(self):
        pass

    @abstractmethod
    def buscarDocente(self, idDocente):
        pass

    @abstractmethod
    def docentesDe(self, carrera, asignatura):
        pass

    @abstractmethod
    def guardarDocente(self, cedula, nombre, apellido, titulo, disponibilidad, vinculos):
        pass

    @abstractmethod
    def desvincularAsignatura(self, carrera, asignatura):
        pass

    @abstractmethod
    def eliminarDocente(self, docente):
        pass

    @abstractmethod
    def avisosCarga(self):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Gestión de aulas y laboratorios
class IServicioSalones(ABC):
    @abstractmethod
    def salones(self):
        pass

    @abstractmethod
    def buscarSalon(self, idSalon):
        pass

    @abstractmethod
    def salonesAptos(self, asignatura, paralelo):
        pass

    @abstractmethod
    def agregarSalon(self, datos):
        pass

    @abstractmethod
    def eliminarSalon(self, salon):
        pass

    @abstractmethod
    def alternarDisponibilidad(self, salon):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Gestión de paralelos
class IServicioParalelos(ABC):
    @abstractmethod
    def buscarParalelo(self, carrera, nivel, letra):
        pass

    @abstractmethod
    def paralelosDe(self, carrera, nivel):
        pass

    @abstractmethod
    def agregarParalelo(self, carrera, nivel, letra, capacidad):
        pass

    @abstractmethod
    def eliminarParalelo(self, paralelo):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Almacenamiento y consulta de los horarios creados
class IServicioHorarios(ABC):
    @abstractmethod
    def horarios(self):
        pass

    @abstractmethod
    def buscarHorario(self, carrera, nivel, letra, periodo):
        pass

    @abstractmethod
    def suscribirObservadores(self, horario):
        pass

    @abstractmethod
    def registrarHorario(self, horario):
        pass

    @abstractmethod
    def eliminarHorario(self, horario):
        pass

    @abstractmethod
    def clasesUsando(self, criterio):
        pass

    @abstractmethod
    def iniciarEdicion(self, horario):
        pass

    @abstractmethod
    def guardar(self):
        pass

    @abstractmethod
    def avisosCarga(self):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Generación automática de horarios
class IGeneradorHorarios(ABC):
    @abstractmethod
    def nombresEstrategias(self):
        pass

    @abstractmethod
    def generar(self, carrera, nivel, periodo, nombreEstrategia):
        pass


# Interfaz
# Principio de segregación de interfaces (ISP)
# Inicio de sesión y gestión de gestores académicos
class IServicioAutenticacion(ABC):
    @abstractmethod
    def autenticar(self, usuario, clave):
        pass

    @abstractmethod
    def gestores(self):
        pass

    @abstractmethod
    def agregar(self, usuario, nombre, clave):
        pass

    @abstractmethod
    def cambiarClave(self, gestor, nueva):
        pass

    @abstractmethod
    def cambiarUsuario(self, gestor, nuevoUsuario):
        pass

    @abstractmethod
    def eliminar(self, gestor):
        pass
