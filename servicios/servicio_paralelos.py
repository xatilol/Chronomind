from dominio.paralelo import Paralelo
from servicios.contratos import IServicioCarreras, IServicioParalelos


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Gestiona los paralelos; persiste en paralelos.json
class ServicioParalelos(IServicioParalelos):
    def __init__(self, repositorio, carreras: IServicioCarreras):
        self.__repositorio = repositorio
        self.__paralelos = []
        for d in repositorio.cargar():
            carrera = carreras.buscarCarrera(d["carrera"])
            if carrera is not None:
                self.__paralelos.append(Paralelo(d["letraParalelo"], d["capacidadEstudiante"],
                                                 carrera, d["nivel"]))

    def __guardar(self):
        self.__repositorio.guardar([p.a_diccionario() for p in self.__paralelos])

    def buscarParalelo(self, carrera, nivel, letra):
        return next((p for p in self.__paralelos if p.carrera is carrera and p.nivel == nivel
                     and p.letraParalelo == letra.strip().upper()), None)

    def paralelosDe(self, carrera, nivel):
        return sorted((p for p in self.__paralelos if p.carrera is carrera and p.nivel == nivel),
                      key=lambda p: p.letraParalelo)

    def agregarParalelo(self, carrera, nivel, letra, capacidad):
        paralelo = Paralelo(letra, capacidad, carrera, nivel)
        if self.buscarParalelo(carrera, nivel, paralelo.letraParalelo) is not None:
            raise ValueError("Ese paralelo ya existe en ese nivel.")
        self.__paralelos.append(paralelo)
        self.__guardar()

    def eliminarParalelo(self, paralelo):
        self.__paralelos.remove(paralelo)
        self.__guardar()
