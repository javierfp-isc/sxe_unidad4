import unittest

from ejercicios import ej07_herencia as ej


class TestModelo(unittest.TestCase):

    def test_create_lista(self):
        """Ej. 7 · Modelo.create: una lista de diccionarios con ids consecutivos"""
        modelo = ej.Modelo()
        creados = modelo.create([{"name": "A"}, {"name": "B"}])
        self.assertEqual(creados, [{"name": "A", "id": 1}, {"name": "B", "id": 2}])
        self.assertEqual(modelo.create([{"name": "C"}])[0]["id"], 3)
        self.assertEqual(len(modelo._registros), 3)

    def test_create_diccionario(self):
        """Ej. 7 · Modelo.create: un único diccionario se trata como lista de uno"""
        modelo = ej.Modelo()
        self.assertEqual(modelo.create({"name": "A"}), [{"name": "A", "id": 1}])

    def test_create_copia(self):
        """Ej. 7 · Modelo.create: guarda copias y no modifica los valores recibidos"""
        modelo = ej.Modelo()
        vals = {"name": "A"}
        modelo.create([vals])
        self.assertEqual(vals, {"name": "A"}, "el diccionario recibido no debe cambiar")

    def test_search(self):
        """Ej. 7 · Modelo.search: reutiliza buscar() del ejercicio 5"""
        modelo = ej.Modelo()
        modelo.create([{"name": "A", "paginas": 50}, {"name": "B", "paginas": 300}])
        self.assertEqual([r["name"] for r in modelo.search([("paginas", ">", 100)])], ["B"])


class TestLibro(unittest.TestCase):

    def test_herencia(self):
        """Ej. 7 · Libro: hereda de Modelo y redefine _name"""
        self.assertTrue(issubclass(ej.Libro, ej.Modelo))
        self.assertEqual(ej.Libro._name, "biblioteca.libro")
        self.assertIsNone(ej.Modelo._name)

    def test_create_disponible(self):
        """Ej. 7 · Libro.create: añade disponible=True y llama a super()"""
        libros = ej.Libro()
        creados = libros.create([{"name": "A"}, {"name": "B", "disponible": False}])
        self.assertEqual(creados, [{"name": "A", "disponible": True, "id": 1},
                                   {"name": "B", "disponible": False, "id": 2}])
        self.assertEqual(len(libros._registros), 2, "los registros deben guardarse con super().create()")
        self.assertEqual(libros.create({"name": "C"})[0]["id"], 3)

    def test_create_sin_titulo(self):
        """Ej. 7 · Libro.create: ValueError si falta el título"""
        libros = ej.Libro()
        with self.assertRaises(ValueError) as contexto:
            libros.create([{"paginas": 100}])
        self.assertIn("Todo libro necesita un título", str(contexto.exception))
        self.assertEqual(libros._registros, [])

    def test_create_no_modifica(self):
        """Ej. 7 · Libro.create: no modifica los diccionarios recibidos"""
        vals = {"name": "A"}
        ej.Libro().create([vals])
        self.assertEqual(vals, {"name": "A"})
