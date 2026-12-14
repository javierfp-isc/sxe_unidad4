"""Ejercicio 3. Solución."""


def en_mayusculas(nombres):
    return [nombre.upper() for nombre in nombres]


def mas_caros_que(precios, limite):
    return [precio for precio in precios if precio > limite]


def anadir_dependencia(depends, modulo):
    nueva = list(depends)
    if modulo not in nueva:
        nueva.append(modulo)
    return nueva


def ordenar_por_precio(productos):
    return sorted(productos, key=lambda producto: producto[1])


def etiquetas_unicas(etiquetas):
    return sorted(set(etiquetas))


def total_lineas(lineas):
    total = 0
    for cantidad, precio in lineas:
        total += cantidad * precio
    return round(total, 2)
