import unittest

from ejercicios import ej03_listas as ej


class TestListas(unittest.TestCase):

    def test_en_mayusculas(self):
        """Ej. 3 · en_mayusculas: lista nueva en mayúsculas"""
        self.assertEqual(ej.en_mayusculas(["base", "sale"]), ["BASE", "SALE"])
        self.assertEqual(ej.en_mayusculas([]), [])

    def test_mas_caros_que(self):
        """Ej. 3 · mas_caros_que: filtra y conserva el orden"""
        self.assertEqual(ej.mas_caros_que([12.5, 3, 40, 8], 10), [12.5, 40])
        self.assertEqual(ej.mas_caros_que([10, 10], 10), [])

    def test_anadir_dependencia(self):
        """Ej. 3 · anadir_dependencia: lista nueva y la original sin cambios"""
        deps = ["base"]
        self.assertEqual(ej.anadir_dependencia(deps, "mail"), ["base", "mail"])
        self.assertEqual(deps, ["base"], "la lista original no debe modificarse")
        self.assertEqual(ej.anadir_dependencia(["base", "mail"], "base"), ["base", "mail"])
        self.assertIsNot(ej.anadir_dependencia(deps, "base"), deps, "debe devolver una lista nueva")

    def test_ordenar_por_precio(self):
        """Ej. 3 · ordenar_por_precio: ordena tuplas por su segundo elemento"""
        productos = [("Silla", 45.0), ("Lápiz", 0.5), ("Mesa", 120.0)]
        self.assertEqual(ej.ordenar_por_precio(productos),
                         [("Lápiz", 0.5), ("Silla", 45.0), ("Mesa", 120.0)])
        self.assertEqual(productos[0], ("Silla", 45.0), "la lista original no debe modificarse")

    def test_etiquetas_unicas(self):
        """Ej. 3 · etiquetas_unicas: sin duplicados y en orden alfabético"""
        self.assertEqual(ej.etiquetas_unicas(["vip", "cliente", "vip", "proveedor", "cliente"]),
                         ["cliente", "proveedor", "vip"])
        self.assertIsInstance(ej.etiquetas_unicas(["a"]), list)

    def test_total_lineas(self):
        """Ej. 3 · total_lineas: suma cantidad × precio de cada tupla"""
        self.assertEqual(ej.total_lineas([(2, 10.0), (1, 5.5)]), 25.5)
        self.assertEqual(ej.total_lineas([(3, 0.1)]), 0.3)
        self.assertEqual(ej.total_lineas([]), 0)
