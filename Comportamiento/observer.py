from abc import ABC, abstractmethod

class Suscriptor(ABC):
    @abstractmethod
    def actualizar(self, sujeto):
        pass


class ServicioClima:
    def __init__(self):
        self.temperatura = 0
        self.suscriptores = []

    def agregar_suscriptor(self, suscriptor):
        self.suscriptores.append(suscriptor)

    def eliminar_suscriptor(self, suscriptor):
        self.suscriptores.remove(suscriptor)

    def notificar_suscriptores(self):
        for suscriptor in self.suscriptores:
            suscriptor.actualizar(self)

    def set_temperatura(self, temperatura):
        self.temperatura = temperatura
        print(f"\nLa temperatura cambió a {self.temperatura}°C")
        self.notificar_suscriptores()

class Usuario(Suscriptor):
    def __init__(self, nombre):
        self.nombre = nombre

    def actualizar(self, sujeto):
        print(f"{self.nombre} recibe alerta: nueva temperatura {sujeto.temperatura}°C")


servicio = ServicioClima()

usuario1 = Usuario("Ana")
usuario2 = Usuario("Luis")

servicio.agregar_suscriptor(usuario1)
servicio.agregar_suscriptor(usuario2)

servicio.set_temperatura(25)
servicio.set_temperatura(30)
