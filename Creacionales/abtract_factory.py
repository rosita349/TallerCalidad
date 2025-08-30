from abc import ABC, abstractmethod


class Telefono(ABC):
    @abstractmethod
    def encender(self):
        pass

class Tablet(ABC):
    @abstractmethod
    def encender(self):
        pass


class TelefonoAndroid(Telefono):
    def encender(self):
        print("Encendiendo teléfono Android")

class TabletAndroid(Tablet):
    def encender(self):
        print("Encendiendo tablet Android")



class TelefonoiOS(Telefono):
    def encender(self):
        print("Encendiendo teléfono iOS")

class TabletiOS(Tablet):
    def encender(self):
        print("Encendiendo tablet iOS")


class FabricaDispositivos(ABC):
    @abstractmethod
    def crear_telefono(self) -> Telefono:
        pass

    @abstractmethod
    def crear_tablet(self) -> Tablet:
        pass


class FabricaAndroid(FabricaDispositivos):
    def crear_telefono(self) -> Telefono:
        return TelefonoAndroid()

    def crear_tablet(self) -> Tablet:
        return TabletAndroid()

class FabricaiOS(FabricaDispositivos):
    def crear_telefono(self) -> Telefono:
        return TelefonoiOS()

    def crear_tablet(self) -> Tablet:
        return TabletiOS()



def encender_dispositivos(fabrica: FabricaDispositivos):
    telefono = fabrica.crear_telefono()
    tablet = fabrica.crear_tablet()

    telefono.encender()
    tablet.encender()



tipo = "iOS" 

if tipo == "Android":
    fabrica = FabricaAndroid()
elif tipo == "iOS":
    fabrica = FabricaiOS()
else:
    raise ValueError("Tipo de dispositivo no soportado")

encender_dispositivos(fabrica)
