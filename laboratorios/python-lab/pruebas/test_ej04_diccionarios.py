import unittest

from ejercicios import ej04_diccionarios as ej


class TestDiccionarios(unittest.TestCase):

    def test_crear_manifiesto(self):
        """Ej. 4 · crear_manifiesto: claves del manifiesto y depends por defecto"""
        self.assertEqual(ej.crear_manifiesto("Biblioteca"),
                         {"name": "Biblioteca", "version": "1.0", "depends": ["base"],
                          "license": "LGPL-3"})
        self.assertEqual(ej.crear_manifiesto("Ventas", ["base", "sale"])["depends"], ["base", "sale"])

    def test_crear_manifiesto_sin_lista_compartida(self):
        """Ej. 4 · crear_manifiesto: cada manifiesto tiene su propia lista depends"""
        uno = ej.crear_manifiesto("Uno")
        uno["depends"].append("mail")
        self.assertEqual(ej.crear_manifiesto("Dos")["depends"], ["base"],
                         "la lista por defecto se comparte entre llamadas")

    def test_valores_create(self):
        """Ej. 4 · valores_create: la categoría solo aparece si se indica"""
        self.assertEqual(ej.valores_create("Mesa", 120.0), {"name": "Mesa", "precio": 120.0})
        self.assertEqual(ej.valores_create("Mesa", 120.0, "Muebles"),
                         {"name": "Mesa", "precio": 120.0, "categoria": "Muebles"})

    def test_aplicar_write(self):
        """Ej. 4 · aplicar_write: diccionario nuevo y los originales sin cambios"""
        registro = {"name": "Mesa", "precio": 120.0}
        vals = {"precio": 99.0, "stock": 4}
        self.assertEqual(ej.aplicar_write(registro, vals), {"name": "Mesa", "precio": 99.0, "stock": 4})
        self.assertEqual(registro, {"name": "Mesa", "precio": 120.0}, "el registro original no debe cambiar")
        self.assertEqual(vals, {"precio": 99.0, "stock": 4})

    def test_resumen(self):
        """Ej. 4 · resumen: una línea 'clave: valor' por campo, ordenadas"""
        self.assertEqual(ej.resumen({"precio": 99.0, "name": "Mesa"}), "name: Mesa\nprecio: 99.0")
        self.assertEqual(ej.resumen({}), "")

    def test_contar_por_estado(self):
        """Ej. 4 · contar_por_estado: recuento con get()"""
        registros = [{"estado": "borrador"}, {"estado": "hecho"}, {"estado": "borrador"}]
        self.assertEqual(ej.contar_por_estado(registros), {"borrador": 2, "hecho": 1})
        self.assertEqual(ej.contar_por_estado([]), {})
