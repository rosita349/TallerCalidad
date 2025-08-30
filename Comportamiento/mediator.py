from abc import ABC, abstractmethod

class TorreControl(ABC):
    @abstractmethod
    def notificar(self, mensaje, avion):
        pass

class TorreControlConcreta(TorreControl):
    def __init__(self):
        self.aviones = []

    def registrar_avion(self, avion):
        self.aviones.append(avion)

    def notificar(self, mensaje, avion):
        for a in self.aviones:
            if a != avion:
                a.recibir_mensaje(mensaje)
        print(f"Torre de control envía mensaje: {mensaje} para {avion.nombre}")

class Avion:
    def __init__(self, nombre, torre):
        self.nombre = nombre
        self.torre = torre
        self.torre.registrar_avion(self)

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} comunica: {mensaje}")
        self.torre.notificar(mensaje, self)

    def recibir_mensaje(self, mensaje):
        print(f"{self.nombre} recibe mensaje: {mensaje}")


torre = TorreControlConcreta()

avion1 = Avion("Avión A", torre)
avion2 = Avion("Avión B", torre)
avion3 = Avion("Avión C", torre)

avion1.enviar_mensaje("Solicito permiso para aterrizar")
avion2.enviar_mensaje("Solicito permiso para despegar")
avion3.enviar_mensaje("Cambio de pista solicitado")
