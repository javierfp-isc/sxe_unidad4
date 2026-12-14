"""Ejercicio 4. Diccionarios.

En Odoo, el manifiesto de un módulo es un diccionario, y los valores que
reciben create() y write() también. Aquí representamos cada registro como un
diccionario {'campo': valor, ...}.

Comprueba el resultado con:

    python3 comprobar.py 4
"""


def crear_manifiesto(nombre, depends=None):
    """Devuelve un diccionario con la forma de un manifiesto de Odoo.

    Claves: 'name' (el nombre recibido), 'version' ('1.0'), 'depends' (la lista
    recibida o, si no se indica, ['base']) y 'license' ('LGPL-3').

    >>> crear_manifiesto('Biblioteca')
    {'name': 'Biblioteca', 'version': '1.0', 'depends': ['base'], 'license': 'LGPL-3'}

    Pista: compara con `if depends is None:`. No uses una lista como valor por
    defecto del parámetro.
    """
    raise NotImplementedError("Completa crear_manifiesto")


def valores_create(nombre, precio, categoria=None):
    """Devuelve el diccionario de valores para crear un producto.

    Siempre tiene las claves 'name' y 'precio'. La clave 'categoria' solo
    aparece si se indica una categoría.

    >>> valores_create('Mesa', 120.0)
    {'name': 'Mesa', 'precio': 120.0}
    >>> valores_create('Mesa', 120.0, 'Muebles')
    {'name': 'Mesa', 'precio': 120.0, 'categoria': 'Muebles'}
    """
    raise NotImplementedError("Completa valores_create")


def aplicar_write(registro, vals):
    """Devuelve un diccionario NUEVO con el registro actualizado con `vals`.

    Las claves de `vals` sustituyen o se añaden a las del registro. Ni
    `registro` ni `vals` deben cambiar.

    >>> aplicar_write({'name': 'Mesa', 'precio': 120.0}, {'precio': 99.0})
    {'name': 'Mesa', 'precio': 99.0}

    Pista: dict(registro) crea una copia y el método update() la actualiza.
    """
    raise NotImplementedError("Completa aplicar_write")


def resumen(registro):
    """Devuelve un texto con una línea 'clave: valor' por cada campo, ordenado por clave.

    >>> print(resumen({'precio': 99.0, 'name': 'Mesa'}))
    name: Mesa
    precio: 99.0

    Pista: sorted(registro.items()) devuelve los pares (clave, valor) ordenados,
    y '\\n'.join(lista) une las líneas.
    """
    raise NotImplementedError("Completa resumen")


def contar_por_estado(registros):
    """Cuenta cuántos registros hay en cada estado.

    `registros` es una lista de diccionarios con la clave 'estado'.

    >>> contar_por_estado([{'estado': 'borrador'}, {'estado': 'hecho'}, {'estado': 'borrador'}])
    {'borrador': 2, 'hecho': 1}

    Pista: contador.get(estado, 0) devuelve 0 si el estado aún no está en el diccionario.
    """
    raise NotImplementedError("Completa contar_por_estado")
