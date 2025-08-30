from abc import ABC, abstractmethod


class Imagen(ABC):
    @abstractmethod
    def mostrar(self):
        pass



class ImagenReal(Imagen):
    def __init__(self, nombre):
        self.nombre = nombre
        self.cargar_disco()

    def cargar_disco(self):
        print(f"Cargando imagen desde el disco: {self.nombre}")

    def mostrar(self):
        print(f"Mostrando la imagen: {self.nombre}")



class ProxyImagen(Imagen):
    def __init__(self, nombre, usuario):
        self.nombre = nombre
        self.usuario = usuario
        self.imagen_real = None

    def mostrar(self):
        if self.usuario == "admin":
            if self.imagen_real is None:
                self.imagen_real = ImagenReal(self.nombre)  # Solo se carga cuando es necesario
            self.imagen_real.mostrar()
        else:
            print(f"Acceso denegado a {self.nombre} para el usuario: {self.usuario}")



imagen1 = ProxyImagen("foto_confidencial.png", "admin")
imagen1.mostrar()  

imagen2 = ProxyImagen("foto_confidencial.png", "usuario")
imagen2.mostrar() 

