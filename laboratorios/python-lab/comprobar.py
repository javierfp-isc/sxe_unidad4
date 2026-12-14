"""Comprueba automáticamente los ejercicios de la práctica.

Uso (desde la carpeta del laboratorio):
    python3 comprobar.py        # todos los ejercicios
    python3 comprobar.py 3      # solo el ejercicio 3

Cada prueba aparece con uno de estos resultados:
    OK         la función hace lo que pide el enunciado
    PENDIENTE  la función todavía no está hecha (lanza NotImplementedError)
    FALLA      la función devuelve un resultado distinto del esperado
    ERROR      la función se detiene con una excepción inesperada
"""

import sys
import traceback
import unittest
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARPETA))


def pruebas(suite):
    """Recorre una suite de unittest y devuelve sus pruebas una a una."""
    for elemento in suite:
        if isinstance(elemento, unittest.TestSuite):
            yield from pruebas(elemento)
        else:
            yield elemento


def ultima_linea(texto):
    """Devuelve la última línea no vacía de un traceback: el tipo y el mensaje del error."""
    lineas = [linea for linea in texto.strip().splitlines() if linea.strip()]
    return lineas[-1] if lineas else ""


def motivo_fallo(texto):
    """Devuelve la línea AssertionError de un fallo: qué se obtuvo frente a qué se esperaba."""
    for linea in texto.splitlines():
        if linea.startswith("AssertionError"):
            return linea
    return ultima_linea(texto)


def error_de_carga(texto):
    """Devuelve las últimas líneas del error al importar un ejercicio (archivo, línea y causa)."""
    lineas = [linea for linea in texto.strip().splitlines() if linea.strip()]
    return "\n            ".join(lineas[-4:])


def comprobar(numero=None):
    patron = f"test_ej{numero:02d}_*.py" if numero else "test_ej*.py"
    suite = unittest.defaultTestLoader.discover(str(CARPETA / "pruebas"), pattern=patron,
                                                top_level_dir=str(CARPETA))
    resumen = {"OK": 0, "PENDIENTE": 0, "FALLA": 0, "ERROR": 0}

    for prueba in pruebas(suite):
        resultado = unittest.TestResult()
        prueba.run(resultado)
        descripcion = prueba.shortDescription() or prueba.id()
        detalle = ""
        if prueba.id().startswith("unittest.loader._FailedTest"):
            estado = "ERROR"
            descripcion = (f"No se puede cargar {prueba.id().rsplit('.', 1)[-1]}:"
                           " revisa el ejercicio que prueba (sintaxis, sangría o importaciones)")
            texto = (resultado.errors or resultado.failures)[0][1]
            detalle = error_de_carga(texto)
        elif resultado.failures:
            estado = "FALLA"
            detalle = motivo_fallo(resultado.failures[0][1])
        elif resultado.errors:
            texto = resultado.errors[0][1]
            if "NotImplementedError" in ultima_linea(texto):
                estado = "PENDIENTE"
            else:
                estado = "ERROR"
                detalle = ultima_linea(texto)
        else:
            estado = "OK"
        resumen[estado] += 1
        print(f"[{estado:^9}] {descripcion}")
        if detalle:
            print(f"            {detalle}")

    total = sum(resumen.values())
    if total == 0:
        print("No se ha encontrado ninguna prueba para ese ejercicio.")
        return 1
    print()
    print(f"{resumen['OK']} de {total} pruebas correctas"
          f" · pendientes: {resumen['PENDIENTE']}"
          f" · fallan: {resumen['FALLA']}"
          f" · con error: {resumen['ERROR']}")
    return 0 if resumen["OK"] == total else 1


if __name__ == "__main__":
    try:
        numero = int(sys.argv[1]) if len(sys.argv) > 1 else None
    except ValueError:
        print("Indica el número del ejercicio, por ejemplo: python3 comprobar.py 3")
        sys.exit(2)
    try:
        sys.exit(comprobar(numero))
    except Exception:
        traceback.print_exc()
        sys.exit(2)
