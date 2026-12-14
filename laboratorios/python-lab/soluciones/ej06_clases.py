"""Ejercicio 6. Solución."""


class Producto:
    _name = "sxe.producto"

    def __init__(self, nombre, precio, cantidad=0):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.etiquetas = []

    def valor_stock(self):
        return round(self.precio * self.cantidad, 2)

    def anadir_etiqueta(self, etiqueta):
        if etiqueta not in self.etiquetas:
            self.etiquetas.append(etiqueta)

    def __str__(self):
        return f"{self.nombre} ({self.precio:.2f} €)"


class Almacen:

    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def buscar(self, nombre):
        for producto in self.productos:
            if producto.nombre == nombre:
                return producto
        return None

    def valor_total(self):
        return round(sum(producto.valor_stock() for producto in self.productos), 2)

    def agotados(self):
        return [producto.nombre for producto in self.productos if producto.cantidad == 0]
