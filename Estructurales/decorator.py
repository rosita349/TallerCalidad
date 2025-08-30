from abc import ABC, abstractmethod


class Cafe(ABC):
    @abstractmethod
    def descripcion(self):
        pass

    @abstractmethod
    def precio(self):
        pass


class CafeSimple(Cafe):
    def descripcion(self):
        return "Café simple"

    def precio(self):
        return 2.0


class CafeDecorador(Cafe):
    def __init__(self, cafe):
        self.cafe = cafe

    def descripcion(self):
        return self.cafe.descripcion()

    def precio(self):
        return self.cafe.precio()


class ConLeche(CafeDecorador):
    def descripcion(self):
        return self.cafe.descripcion() + ", con leche"

    def precio(self):
        return self.cafe.precio() + 0.5

class ConChocolate(CafeDecorador):
    def descripcion(self):
        return self.cafe.descripcion() + ", con chocolate"

    def precio(self):
        return self.cafe.precio() + 0.7




pedido = CafeSimple()
pedido = ConLeche(pedido)
pedido = ConChocolate(pedido)


print(f"Pedido: {pedido.descripcion()}")
print(f"Precio: ${pedido.precio():.2f}")
