"""Ejercicio 2. Solución."""


def estado_stock(cantidad, minimo=5):
    if cantidad <= 0:
        return "agotado"
    elif cantidad < minimo:
        return "bajo"
    else:
        return "disponible"


def esta_vacio(valor):
    return not valor


def total_pedido(*precios, descuento=0):
    return round(sum(precios) * (1 - descuento / 100), 2)


def servir_pedidos(stock, pedidos):
    servidos = 0
    for cantidad in pedidos:
        if cantidad > stock:
            break
        stock -= cantidad
        servidos += 1
    return servidos, stock


def numerar(nombres):
    resultado = []
    for posicion, nombre in enumerate(nombres):
        resultado.append(f"{posicion + 1}. {nombre}")
    return resultado
