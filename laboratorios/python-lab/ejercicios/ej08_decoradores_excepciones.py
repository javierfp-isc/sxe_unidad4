"""Ejercicio 8. Decoradores y excepciones.

Odoo marca métodos con decoradores, como @api.constrains, y comunica los
errores al usuario lanzando excepciones, como ValidationError. Aquí usarás
versiones simplificadas de ambos.

Comprueba el resultado con:

    python3 comprobar.py 8
"""

from ejercicios.ej07_herencia import Libro


class ValidationError(Exception):
    """Error de validación, a imitación de odoo.exceptions.ValidationError."""


def marcar_restriccion(metodo):
    """Decorador: marca un método como restricción y lo devuelve.

    Un decorador es una función que recibe otra función. Este solo tiene que:

    1. Añadir al método el atributo es_restriccion con el valor True.
    2. Devolver el mismo método.

    Escribir @marcar_restriccion encima de un método equivale a escribir,
    después de definirlo, metodo = marcar_restriccion(metodo).

    Pista: a una función se le pueden añadir atributos como a un objeto:
    metodo.es_restriccion = True
    """
    raise NotImplementedError("Completa marcar_restriccion")


def comprobar_precio(vals):
    """Lanza ValidationError('El precio no puede ser negativo') si vals['precio'] < 0.

    Si el diccionario no tiene la clave 'precio', o el precio es correcto,
    devuelve True.
    """
    raise NotImplementedError("Completa comprobar_precio")


def crear_seguro(modelo, vals_list):
    """Llama a modelo.create(vals_list) sin que un error detenga el programa.

    - Si todo va bien, devuelve (True, registros_creados).
    - Si create() lanza ValidationError o ValueError, devuelve
      (False, mensaje_del_error).

    Pista: try / except (ValidationError, ValueError) as error. str(error)
    devuelve el mensaje.
    """
    raise NotImplementedError("Completa crear_seguro")


class LibroValidado(Libro):
    """Libro que comprueba sus páginas antes de crearse."""

    # TODO: cuando hayas completado marcar_restriccion(), decora este método
    # con @marcar_restriccion (en la línea de encima de def). Si lo decoras
    # antes, el archivo no se puede cargar: el decorador se ejecuta al definir la clase.
    def _check_paginas(self, vals):
        """Lanza ValidationError('El número de páginas debe ser mayor que cero')
        si vals tiene 'paginas' y su valor es 0 o menor."""
        raise NotImplementedError("Completa LibroValidado._check_paginas")

    def create(self, vals_list):
        """Comprueba cada diccionario con _check_paginas() y crea los libros con super().create().

        Admite un diccionario o una lista de diccionarios.
        """
        raise NotImplementedError("Completa LibroValidado.create")
