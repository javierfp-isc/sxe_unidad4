"""Ejercicio 7. Solución."""

from soluciones.ej05_tuplas_dominios import buscar


class Modelo:
    _name = None

    def __init__(self):
        self._registros = []
        self._siguiente_id = 1

    def create(self, vals_list):
        if isinstance(vals_list, dict):
            vals_list = [vals_list]
        creados = []
        for vals in vals_list:
            registro = dict(vals)
            registro["id"] = self._siguiente_id
            self._siguiente_id += 1
            self._registros.append(registro)
            creados.append(registro)
        return creados

    def search(self, dominio):
        return buscar(self._registros, dominio)


class Libro(Modelo):
    _name = "biblioteca.libro"

    def create(self, vals_list):
        if isinstance(vals_list, dict):
            vals_list = [vals_list]
        completos = []
        for vals in vals_list:
            if "name" not in vals:
                raise ValueError("Todo libro necesita un título")
            vals = dict(vals)
            vals.setdefault("disponible", True)
            completos.append(vals)
        return super().create(completos)
