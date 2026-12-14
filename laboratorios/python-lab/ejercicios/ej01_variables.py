"""Ejercicio 1. Variables, tipos de datos y cadenas.

Completa cada función sustituyendo la línea `raise NotImplementedError(...)`
por tu código. Comprueba el resultado con:

    python3 comprobar.py 1
"""


def tipo_de(valor):
    """Devuelve el nombre del tipo de `valor` como cadena.

    >>> tipo_de(42)
    'int'
    >>> tipo_de(None)
    'NoneType'

    Pista: type(valor) devuelve la clase del valor, y toda clase tiene el
    atributo __name__ con su nombre.
    """
    raise NotImplementedError("Completa tipo_de")


def a_entero(texto):
    """Convierte un texto que contiene un número entero en un valor int.

    >>> a_entero('42')
    42
    >>> a_entero(' 7 ')
    7
    """
    raise NotImplementedError("Completa a_entero")


def precio_con_iva(precio, iva=21):
    """Devuelve el precio con el IVA aplicado, redondeado a 2 decimales.

    `iva` es un porcentaje; si no se indica, vale 21.

    >>> precio_con_iva(100)
    121.0
    >>> precio_con_iva(10, 4)
    10.4

    Pista: round(numero, 2) redondea a dos decimales.
    """
    raise NotImplementedError("Completa precio_con_iva")


def ficha_producto(nombre, precio, cantidad):
    """Devuelve una línea de texto con los datos de un producto.

    El precio se muestra siempre con dos decimales:

    >>> ficha_producto('Teclado', 19.9, 3)
    'Teclado | 19.90 € | 3 uds.'

    Pista: en una cadena f, {precio:.2f} escribe el número con dos decimales.
    """
    raise NotImplementedError("Completa ficha_producto")


def nombre_tecnico(nombre):
    """Convierte un nombre legible en un nombre técnico de modelo, al estilo de Odoo.

    Quita los espacios de los extremos, pasa el texto a minúsculas y sustituye
    los espacios intermedios por puntos:

    >>> nombre_tecnico('  Biblioteca Libro ')
    'biblioteca.libro'

    Pista: los métodos strip(), lower() y replace() de las cadenas.
    """
    raise NotImplementedError("Completa nombre_tecnico")
