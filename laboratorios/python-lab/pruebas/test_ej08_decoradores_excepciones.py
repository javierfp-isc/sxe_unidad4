import unittest

from ejercicios import ej08_decoradores_excepciones as ej


class TestDecoradores(unittest.TestCase):

    def test_marcar_restriccion(self):
        """Ej. 8 · marcar_restriccion: añade es_restriccion y devuelve la misma función"""
        def comprobar():
            return "hecho"

        resultado = ej.marcar_restriccion(comprobar)
        self.assertIs(resultado, comprobar, "el decorador debe devolver la misma función")
        self.assertIs(comprobar.es_restriccion, True)
        self.assertEqual(resultado(), "hecho")

    def test_check_paginas_decorado(self):
        """Ej. 8 · LibroValidado._check_paginas: lleva el decorador @marcar_restriccion"""
        self.assertIs(getattr(ej.LibroValidado._check_paginas, "es_restriccion", False), True,
                      "falta @marcar_restriccion encima de _check_paginas")


class TestExcepciones(unittest.TestCase):

    def test_comprobar_precio(self):
        """Ej. 8 · comprobar_precio: True o ValidationError"""
        self.assertIs(ej.comprobar_precio({"precio": 10}), True)
        self.assertIs(ej.comprobar_precio({}), True)
        with self.assertRaises(ej.ValidationError) as contexto:
            ej.comprobar_precio({"precio": -1})
        self.assertIn("El precio no puede ser negativo", str(contexto.exception))

    def test_libro_validado(self):
        """Ej. 8 · LibroValidado.create: comprueba las páginas y llama a super()"""
        libros = ej.LibroValidado()
        creados = libros.create({"name": "A", "paginas": 120})
        self.assertEqual(creados, [{"name": "A", "paginas": 120, "disponible": True, "id": 1}])
        with self.assertRaises(ej.ValidationError):
            libros.create([{"name": "B", "paginas": 0}])
        self.assertEqual(len(libros._registros), 1)

    def test_crear_seguro(self):
        """Ej. 8 · crear_seguro: captura ValidationError y ValueError"""
        libros = ej.LibroValidado()
        self.assertEqual(ej.crear_seguro(libros, {"name": "A"}),
                         (True, [{"name": "A", "disponible": True, "id": 1}]))
        self.assertEqual(ej.crear_seguro(libros, {"name": "B", "paginas": -5}),
                         (False, "El número de páginas debe ser mayor que cero"))
        self.assertEqual(ej.crear_seguro(libros, {"paginas": 10}),
                         (False, "Todo libro necesita un título"))
