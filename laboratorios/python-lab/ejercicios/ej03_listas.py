"""Ejercicio 3. Listas, tuplas y conjuntos.

Comprueba el resultado con:

    python3 comprobar.py 3
"""


def en_mayusculas(nombres):
    """Devuelve una lista nueva con los nombres en mayúsculas.

    >>> en_mayusculas(['base', 'sale'])
    ['BASE', 'SALE']

    Pista: una comprensión de lista.
    """
    raise NotImplementedError("Completa en_mayusculas")


def mas_caros_que(precios, limite):
    """Devuelve una lista nueva con los precios mayores que `limite`, en su orden.

    >>> mas_caros_que([12.5, 3, 40, 8], 10)
    [12.5, 40]
    """
    raise NotImplementedError("Completa mas_caros_que")


def anadir_dependencia(depends, modulo):
    """Devuelve una lista NUEVA con `modulo` añadido al final, si no estaba ya.

    La lista `depends` recibida no debe cambiar.

    >>> deps = ['base']
    >>> anadir_dependencia(deps, 'mail')
    ['base', 'mail']
    >>> deps
    ['base']

    Pista: list(depends) crea una copia. Si haces depends.append(...), modificas
    también la lista de quien llamó a la función.
    """
    raise NotImplementedError("Completa anadir_dependencia")


def ordenar_por_precio(productos):
    """Devuelve una lista nueva con los productos ordenados de menor a mayor precio.

    Cada producto es una tupla (nombre, precio). La lista original no cambia.

    >>> ordenar_por_precio([('Silla', 45.0), ('Lápiz', 0.5), ('Mesa', 120.0)])
    [('Lápiz', 0.5), ('Silla', 45.0), ('Mesa', 120.0)]

    Pista: sorted() con el argumento key=lambda producto: producto[1].
    """
    raise NotImplementedError("Completa ordenar_por_precio")


def etiquetas_unicas(etiquetas):
    """Devuelve las etiquetas sin repetir, ordenadas alfabéticamente, en una lista.

    >>> etiquetas_unicas(['vip', 'cliente', 'vip', 'proveedor', 'cliente'])
    ['cliente', 'proveedor', 'vip']

    Pista: set() elimina duplicados y sorted() devuelve una lista ordenada.
    """
    raise NotImplementedError("Completa etiquetas_unicas")


def total_lineas(lineas):
    """Calcula el importe total de las líneas de un pedido, redondeado a 2 decimales.

    Cada línea es una tupla (cantidad, precio_unitario).

    >>> total_lineas([(2, 10.0), (1, 5.5)])
    25.5

    Pista: en un for se puede desempaquetar cada tupla: for cantidad, precio in lineas:
    """
    raise NotImplementedError("Completa total_lineas")
