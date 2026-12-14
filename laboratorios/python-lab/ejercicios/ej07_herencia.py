"""Ejercicio 7. Herencia, super() e importaciones.

Modelo es una imitación muy reducida de un modelo de Odoo: guarda registros
(diccionarios) en una lista. En Odoo, create() recibe una lista de
diccionarios, uno por registro, y los modelos que lo sobrescriben añaden su
lógica y después llaman a super().create().

Este archivo importa la función buscar() del ejercicio 5: termina antes ese
ejercicio.

Comprueba el resultado con:

    python3 comprobar.py 7
"""

from ejercicios.ej05_tuplas_dominios import buscar


class Modelo:
    """Clase base de los modelos del ejercicio."""

    _name = None

    def __init__(self):
        self._registros = []
        self._siguiente_id = 1

    def create(self, vals_list):
        """Crea un registro por cada diccionario de `vals_list` y devuelve la lista de registros creados.

        - Si `vals_list` es un único diccionario, trátalo como una lista de un
          elemento ([vals_list]).
        - Cada registro es una COPIA del diccionario de valores con una clave
          más, 'id', que vale 1 para el primer registro del modelo, 2 para el
          segundo, etc.
        - Guarda cada registro en self._registros.

        >>> m = Modelo()
        >>> m.create([{'name': 'A'}, {'name': 'B'}])
        [{'name': 'A', 'id': 1}, {'name': 'B', 'id': 2}]

        Pista: isinstance(vals_list, dict) indica si se ha recibido un diccionario.
        """
        raise NotImplementedError("Completa Modelo.create")

    def search(self, dominio):
        """Devuelve los registros que cumplen el dominio (usa buscar() del ejercicio 5)."""
        return buscar(self._registros, dominio)


class Libro(Modelo):
    """Modelo de libros: hereda de Modelo y amplía create()."""

    _name = "biblioteca.libro"

    def create(self, vals_list):
        """Completa los valores de cada libro y crea los registros con el create() de Modelo.

        - Admite un diccionario o una lista de diccionarios, como Modelo.create().
        - Si un diccionario no tiene la clave 'name', lanza ValueError con el
          mensaje 'Todo libro necesita un título'.
        - Si no tiene la clave 'disponible', la añade con el valor True.
        - No modifiques los diccionarios recibidos: trabaja con copias.
        - Devuelve lo que devuelva super().create(...).
        """
        raise NotImplementedError("Completa Libro.create")
