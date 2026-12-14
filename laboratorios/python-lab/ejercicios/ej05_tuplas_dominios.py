"""Ejercicio 5. Tuplas y dominios de búsqueda.

En Odoo, las opciones de un campo Selection son una lista de tuplas
(clave, etiqueta), y un dominio de búsqueda es una lista de condiciones
(campo, operador, valor). Aquí escribirás una versión muy simplificada del
filtrado que hace Odoo, sobre registros representados como diccionarios.

Comprueba el resultado con:

    python3 comprobar.py 5
"""

ESTADOS = [
    ("borrador", "Borrador"),
    ("confirmado", "Confirmado"),
    ("cancelado", "Cancelado"),
]


def etiqueta(selection, clave):
    """Devuelve la etiqueta que corresponde a `clave` en una lista de opciones.

    Si la clave no existe, devuelve una cadena vacía.

    >>> etiqueta(ESTADOS, 'confirmado')
    'Confirmado'
    >>> etiqueta(ESTADOS, 'otro')
    ''

    Pista: dict(selection) convierte la lista de tuplas en un diccionario.
    """
    raise NotImplementedError("Completa etiqueta")


def cumple(registro, condicion):
    """Indica si un registro cumple una condición (campo, operador, valor).

    Operadores admitidos: '=', '!=', '>', '>=', '<', '<=', 'in' y 'not in'.
    Con cualquier otro operador lanza ValueError con el mensaje
    'Operador no admitido: <operador>'.

    >>> cumple({'name': 'Mesa', 'precio': 120.0}, ('precio', '>', 100))
    True
    >>> cumple({'estado': 'borrador'}, ('estado', 'in', ['confirmado', 'cancelado']))
    False

    Pista: desempaqueta la tupla: campo, operador, valor = condicion
    """
    raise NotImplementedError("Completa cumple")


def buscar(registros, dominio):
    """Devuelve una lista con los registros que cumplen TODAS las condiciones del dominio.

    Un dominio vacío ([]) devuelve todos los registros.

    >>> libros = [{'name': 'A', 'paginas': 90}, {'name': 'B', 'paginas': 400}]
    >>> buscar(libros, [('paginas', '>', 100)])
    [{'name': 'B', 'paginas': 400}]

    Pista: la función all() devuelve True si todos los elementos son verdaderos.
    """
    raise NotImplementedError("Completa buscar")
