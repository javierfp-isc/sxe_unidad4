"""Ejercicio 4. Solución."""


def crear_manifiesto(nombre, depends=None):
    if depends is None:
        depends = ["base"]
    return {
        "name": nombre,
        "version": "1.0",
        "depends": depends,
        "license": "LGPL-3",
    }


def valores_create(nombre, precio, categoria=None):
    vals = {"name": nombre, "precio": precio}
    if categoria is not None:
        vals["categoria"] = categoria
    return vals


def aplicar_write(registro, vals):
    nuevo = dict(registro)
    nuevo.update(vals)
    return nuevo


def resumen(registro):
    lineas = [f"{clave}: {valor}" for clave, valor in sorted(registro.items())]
    return "\n".join(lineas)


def contar_por_estado(registros):
    contador = {}
    for registro in registros:
        estado = registro["estado"]
        contador[estado] = contador.get(estado, 0) + 1
    return contador
