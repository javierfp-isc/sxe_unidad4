"""Ejercicio 6. Clases y objetos.

Comprueba el resultado con:

    python3 comprobar.py 6
"""


class Producto:
    """Un producto del almacén.

    - `_name` es un atributo de clase: lo comparten todos los productos.
    - nombre, precio, cantidad y etiquetas son atributos de instancia: cada
      producto tiene los suyos.
    """

    _name = "sxe.producto"

    def __init__(self, nombre, precio, cantidad=0):
        """Guarda nombre, precio y cantidad en el objeto y crea su lista de etiquetas.

        Después de Producto('Mesa', 120.0) deben existir mesa.nombre,
        mesa.precio, mesa.cantidad (0) y mesa.etiquetas (una lista vacía).

        Pista: crea la lista aquí con self.etiquetas = []. Si la declararas
        como atributo de clase, todos los productos compartirían la misma lista.
        """
        raise NotImplementedError("Completa Producto.__init__")

    def valor_stock(self):
        """Devuelve precio × cantidad, redondeado a 2 decimales."""
        raise NotImplementedError("Completa Producto.valor_stock")

    def anadir_etiqueta(self, etiqueta):
        """Añade la etiqueta a la lista del producto si no la tenía ya."""
        raise NotImplementedError("Completa Producto.anadir_etiqueta")

    def __str__(self):
        """Texto que muestra print(producto), con el precio a dos decimales.

        >>> print(Producto('Mesa', 120))
        Mesa (120.00 €)
        """
        raise NotImplementedError("Completa Producto.__str__")


class Almacen:
    """Un almacén que guarda una lista de objetos Producto."""

    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        """Añade un producto al almacén."""
        raise NotImplementedError("Completa Almacen.agregar")

    def buscar(self, nombre):
        """Devuelve el producto con ese nombre, o None si no está en el almacén."""
        raise NotImplementedError("Completa Almacen.buscar")

    def valor_total(self):
        """Devuelve la suma del valor de stock de todos los productos, redondeada a 2 decimales."""
        raise NotImplementedError("Completa Almacen.valor_total")

    def agotados(self):
        """Devuelve una lista con los nombres de los productos con cantidad 0."""
        raise NotImplementedError("Completa Almacen.agotados")
