"""Ejercicio 2. Control de flujo y funciones.

Comprueba el resultado con:

    python3 comprobar.py 2
"""


def estado_stock(cantidad, minimo=5):
    """Devuelve el estado del stock de un producto según su cantidad.

    - 'agotado' si la cantidad es 0 o menor.
    - 'bajo' si es mayor que 0 pero menor que `minimo`.
    - 'disponible' en el resto de casos.

    >>> estado_stock(0)
    'agotado'
    >>> estado_stock(3)
    'bajo'
    >>> estado_stock(3, minimo=2)
    'disponible'
    """
    raise NotImplementedError("Completa estado_stock")


def esta_vacio(valor):
    """Devuelve True si Python considera `valor` falso y False en caso contrario.

    Son falsos None, False, el cero de cualquier tipo numérico y las
    secuencias y colecciones vacías ('', [], (), {}, set()).

    >>> esta_vacio([])
    True
    >>> esta_vacio('Odoo')
    False

    Pista: el operador not.
    """
    raise NotImplementedError("Completa esta_vacio")


def total_pedido(*precios, descuento=0):
    """Suma todos los precios recibidos y aplica un descuento en porcentaje.

    Admite cualquier número de precios. El resultado se redondea a 2 decimales.

    >>> total_pedido(10, 20, 30)
    60
    >>> total_pedido(10, 20, 30, descuento=10)
    54.0
    >>> total_pedido()
    0

    Pista: *precios recoge los argumentos en una tupla; sum() suma sus elementos.
    """
    raise NotImplementedError("Completa total_pedido")


def servir_pedidos(stock, pedidos):
    """Sirve una lista de pedidos en orden mientras haya stock suficiente.

    `pedidos` es una lista con la cantidad de cada pedido. Cada pedido servido
    resta su cantidad del stock. En cuanto un pedido no se pueda servir
    completo, se deja de servir (también los siguientes).

    Devuelve una tupla (pedidos_servidos, stock_restante).

    >>> servir_pedidos(10, [3, 4, 5, 1])
    (2, 3)

    Pista: un bucle for con break.
    """
    raise NotImplementedError("Completa servir_pedidos")


def numerar(nombres):
    """Devuelve una lista nueva con cada nombre precedido de su número de orden.

    >>> numerar(['base', 'contacts'])
    ['1. base', '2. contacts']

    Pista: enumerate() devuelve a la vez la posición (desde 0) y el elemento.
    """
    raise NotImplementedError("Completa numerar")
