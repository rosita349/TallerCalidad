import copy
from abc import ABC, abstractmethod


class Figura(ABC):
    def __init__(self, color):
        self.color = color

    def clonar(self):
        return copy.deepcopy(self)

    @abstractmethod
    def __str__(self):
        pass



class Circulo(Figura):
    def __init__(self, color, radio):
        super().__init__(color)
        self.radio = radio

    def __str__(self):
        return f"Círculo de color {self.color} con radio {self.radio}"



class Rectangulo(Figura):
    def __init__(self, color, ancho, alto):
        super().__init__(color)
        self.ancho = ancho
        self.alto = alto

    def __str__(self):
        return f"Rectángulo de color {self.color}, ancho {self.ancho} y alto {self.alto}"




circulo_base = Circulo("Rosado", 20)
rectangulo_base = Rectangulo("Celeste", 20, 15)


circulo1 = circulo_base.clonar()
circulo1.radio = 35

rectangulo1 = rectangulo_base.clonar()
rectangulo1.color = "Verde"
rectangulo1.ancho = 30


print(circulo_base)
print(circulo1)
print(rectangulo_base)
print(rectangulo1)
