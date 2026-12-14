"""Ejercicio 5. Solución."""

ESTADOS = [
    ("borrador", "Borrador"),
    ("confirmado", "Confirmado"),
    ("cancelado", "Cancelado"),
]


def etiqueta(selection, clave):
    return dict(selection).get(clave, "")


def cumple(registro, condicion):
    campo, operador, valor = condicion
    dato = registro.get(campo)
    if operador == "=":
        return dato == valor
    elif operador == "!=":
        return dato != valor
    elif operador == ">":
        return dato > valor
    elif operador == ">=":
        return dato >= valor
    elif operador == "<":
        return dato < valor
    elif operador == "<=":
        return dato <= valor
    elif operador == "in":
        return dato in valor
    elif operador == "not in":
        return dato not in valor
    raise ValueError(f"Operador no admitido: {operador}")


def buscar(registros, dominio):
    return [registro for registro in registros
            if all(cumple(registro, condicion) for condicion in dominio)]
