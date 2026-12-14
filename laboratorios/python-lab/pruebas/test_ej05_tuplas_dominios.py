import unittest

from ejercicios import ej05_tuplas_dominios as ej

LIBROS = [
    {"name": "Python básico", "paginas": 90, "disponible": True, "estado": "borrador"},
    {"name": "Odoo avanzado", "paginas": 400, "disponible": False, "estado": "confirmado"},
    {"name": "PostgreSQL", "paginas": 250, "disponible": True, "estado": "confirmado"},
]


class TestTuplasDominios(unittest.TestCase):

    def test_etiqueta(self):
        """Ej. 5 · etiqueta: busca en una lista de tuplas (clave, etiqueta)"""
        self.assertEqual(ej.etiqueta(ej.ESTADOS, "confirmado"), "Confirmado")
        self.assertEqual(ej.etiqueta(ej.ESTADOS, "otro"), "")

    def test_cumple_comparaciones(self):
        """Ej. 5 · cumple: operadores =, !=, >, >=, <, <="""
        libro = LIBROS[2]
        self.assertTrue(ej.cumple(libro, ("estado", "=", "confirmado")))
        self.assertFalse(ej.cumple(libro, ("estado", "!=", "confirmado")))
        self.assertTrue(ej.cumple(libro, ("paginas", ">", 200)))
        self.assertTrue(ej.cumple(libro, ("paginas", ">=", 250)))
        self.assertFalse(ej.cumple(libro, ("paginas", "<", 250)))
        self.assertTrue(ej.cumple(libro, ("paginas", "<=", 250)))

    def test_cumple_in(self):
        """Ej. 5 · cumple: operadores in y not in"""
        self.assertTrue(ej.cumple(LIBROS[0], ("estado", "in", ["borrador", "cancelado"])))
        self.assertTrue(ej.cumple(LIBROS[1], ("estado", "not in", ["borrador"])))

    def test_cumple_operador_desconocido(self):
        """Ej. 5 · cumple: lanza ValueError con un operador no admitido"""
        with self.assertRaises(ValueError) as contexto:
            ej.cumple(LIBROS[0], ("name", "ilike", "python"))
        self.assertIn("Operador no admitido: ilike", str(contexto.exception))

    def test_buscar(self):
        """Ej. 5 · buscar: todas las condiciones a la vez (AND)"""
        resultado = ej.buscar(LIBROS, [("disponible", "=", True), ("paginas", ">", 100)])
        self.assertEqual([libro["name"] for libro in resultado], ["PostgreSQL"])
        self.assertEqual(ej.buscar(LIBROS, []), LIBROS)
        self.assertEqual(ej.buscar(LIBROS, [("paginas", ">", 1000)]), [])
