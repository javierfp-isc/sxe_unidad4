import unittest

from ejercicios import ej02_flujo_funciones as ej


class TestFlujoFunciones(unittest.TestCase):

    def test_estado_stock(self):
        """Ej. 2 · estado_stock: agotado, bajo y disponible"""
        self.assertEqual(ej.estado_stock(0), "agotado")
        self.assertEqual(ej.estado_stock(-2), "agotado")
        self.assertEqual(ej.estado_stock(3), "bajo")
        self.assertEqual(ej.estado_stock(5), "disponible")
        self.assertEqual(ej.estado_stock(3, minimo=2), "disponible")

    def test_esta_vacio(self):
        """Ej. 2 · esta_vacio: valores que Python considera falsos"""
        for valor in (None, False, 0, 0.0, "", [], (), {}, set()):
            self.assertIs(ej.esta_vacio(valor), True, f"{valor!r} debería considerarse vacío")
        for valor in (1, -1, 0.5, "Odoo", " ", [0], {"name": ""}, True):
            self.assertIs(ej.esta_vacio(valor), False, f"{valor!r} no debería considerarse vacío")

    def test_total_pedido(self):
        """Ej. 2 · total_pedido: número variable de precios y descuento con nombre"""
        self.assertEqual(ej.total_pedido(10, 20, 30), 60)
        self.assertEqual(ej.total_pedido(10, 20, 30, descuento=10), 54.0)
        self.assertEqual(ej.total_pedido(), 0)
        self.assertEqual(ej.total_pedido(9.99, descuento=50), 5.0)

    def test_servir_pedidos(self):
        """Ej. 2 · servir_pedidos: se detiene en el primer pedido que no cabe"""
        self.assertEqual(ej.servir_pedidos(10, [3, 4, 5, 1]), (2, 3))
        self.assertEqual(ej.servir_pedidos(10, [3, 7]), (2, 0))
        self.assertEqual(ej.servir_pedidos(2, [5, 1]), (0, 2))
        self.assertEqual(ej.servir_pedidos(4, []), (0, 4))

    def test_numerar(self):
        """Ej. 2 · numerar: lista numerada desde 1"""
        self.assertEqual(ej.numerar(["base", "contacts"]), ["1. base", "2. contacts"])
        self.assertEqual(ej.numerar([]), [])
