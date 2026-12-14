"""Ejercicio 1. Solución."""


def tipo_de(valor):
    return type(valor).__name__


def a_entero(texto):
    return int(texto)


def precio_con_iva(precio, iva=21):
    return round(precio * (1 + iva / 100), 2)


def ficha_producto(nombre, precio, cantidad):
    return f"{nombre} | {precio:.2f} € | {cantidad} uds."


def nombre_tecnico(nombre):
    return nombre.strip().lower().replace(" ", ".")
