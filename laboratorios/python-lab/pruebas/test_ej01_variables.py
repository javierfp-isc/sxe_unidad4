import unittest

from ejercicios import ej01_variables as ej


class TestVariables(unittest.TestCase):

    def test_tipo_de(self):
        """Ej. 1 · tipo_de: nombre del tipo de int, float, str, bool y None"""
        self.assertEqual(ej.tipo_de(42), "int")
        self.assertEqual(ej.tipo_de(3.5), "float")
        self.assertEqual(ej.tipo_de("hola"), "str")
        self.assertEqual(ej.tipo_de(True), "bool")
        self.assertEqual(ej.tipo_de(None), "NoneType")

    def test_a_entero(self):
        """Ej. 1 · a_entero: convierte texto en int"""
        self.assertEqual(ej.a_entero("42"), 42)
        self.assertEqual(ej.a_entero(" 7 "), 7)
        self.assertIsInstance(ej.a_entero("3"), int)

    def test_precio_con_iva(self):
        """Ej. 1 · precio_con_iva: IVA por defecto y con otro porcentaje"""
        self.assertEqual(ej.precio_con_iva(100), 121.0)
        self.assertEqual(ej.precio_con_iva(10, 4), 10.4)
        self.assertEqual(ej.precio_con_iva(19.99), 24.19)
        self.assertEqual(ej.precio_con_iva(50, iva=0), 50)

    def test_ficha_producto(self):
        """Ej. 1 · ficha_producto: texto con el precio a dos decimales"""
        self.assertEqual(ej.ficha_producto("Teclado", 19.9, 3), "Teclado | 19.90 € | 3 uds.")
        self.assertEqual(ej.ficha_producto("Ratón", 7, 0), "Ratón | 7.00 € | 0 uds.")

    def test_nombre_tecnico(self):
        """Ej. 1 · nombre_tecnico: minúsculas, sin espacios en los extremos y con puntos"""
        self.assertEqual(ej.nombre_tecnico("  Biblioteca Libro "), "biblioteca.libro")
        self.assertEqual(ej.nombre_tecnico("Sale Order Line"), "sale.order.line")
