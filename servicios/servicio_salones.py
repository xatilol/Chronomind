from patrones.factory import FabricaSalones
from servicios.contratos import IServicioSalones


# Herencia
# Polimorfismo
# Principio de responsabilidad única (SRP)
# Inyección de dependencias
# Principio de inversión de dependencias (DIP)
# Gestiona aulas y laboratorios; persiste en salones.json
class ServicioSalones(IServicioSalones):
    def __init__(self, repositorio):
        self.__repositorio = repositorio
        self.__salones = [FabricaSalones.crear(d) for d in repositorio.cargar()]

    def __guardar(self):
        self.__repositorio.guardar([s.a_diccionario() for s in self.__salones])

    def salones(self):
        return self.__salones.copy()

    def buscarSalon(self, idSalon):
        return next((s for s in self.__salones if s.idSalon == idSalon), None)

    # Pone primero las aulas y, entre ellas, la de capacidad suficiente más ajustada
    def salonesAptos(self, asignatura, paralelo):
        if not asignatura.requiereSalon():
            return []
        cupos = min(asignatura.cupos, paralelo.capacidadEstudiante)
        aptos = [s for s in self.__salones if s.estaDisponible() and s.validarCapacidad(cupos)
                 and asignatura.es_salon_apto(s)]
        return sorted(aptos, key=lambda s: (s.tipo != "aula", s.capacidad))

    def agregarSalon(self, datos):
        salon = FabricaSalones.crear(datos)
        if self.buscarSalon(salon.idSalon) is not None:
            raise ValueError("Ya existe un salón con ese código.")
        self.__salones.append(salon)
        self.__guardar()

    def eliminarSalon(self, salon):
        self.__salones.remove(salon)
        self.__guardar()

    def alternarDisponibilidad(self, salon):
        salon.disponible = not salon.disponible
        self.__guardar()
