"""Ejercicio 8. Solución."""

from soluciones.ej07_herencia import Libro


class ValidationError(Exception):
    """Error de validación, a imitación de odoo.exceptions.ValidationError."""


def marcar_restriccion(metodo):
    metodo.es_restriccion = True
    return metodo


def comprobar_precio(vals):
    if vals.get("precio", 0) < 0:
        raise ValidationError("El precio no puede ser negativo")
    return True


def crear_seguro(modelo, vals_list):
    try:
        registros = modelo.create(vals_list)
    except (ValidationError, ValueError) as error:
        return False, str(error)
    return True, registros


class LibroValidado(Libro):

    @marcar_restriccion
    def _check_paginas(self, vals):
        if "paginas" in vals and vals["paginas"] <= 0:
            raise ValidationError("El número de páginas debe ser mayor que cero")

    def create(self, vals_list):
        if isinstance(vals_list, dict):
            vals_list = [vals_list]
        for vals in vals_list:
            self._check_paginas(vals)
        return super().create(vals_list)
