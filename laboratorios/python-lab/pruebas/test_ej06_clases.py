import unittest

from ejercicios import ej06_clases as ej


class TestProducto(unittest.TestCase):

    def test_init(self):
        """Ej. 6 · Producto.__init__: atributos de instancia y cantidad por defecto"""
        mesa = ej.Producto("Mesa", 120.0)
        self.assertEqual((mesa.nombre, mesa.precio, mesa.cantidad), ("Mesa", 120.0, 0))
        self.assertEqual(mesa.etiquetas, [])
        self.assertEqual(ej.Producto("Silla", 45.0, 4).cantidad, 4)

    def test_atributo_de_clase(self):
        """Ej. 6 · Producto._name: atributo de clase compartido"""
        mesa = ej.Producto("Mesa", 120.0)
        self.assertEqual(mesa._name, "sxe.producto")
        self.assertNotIn("_name", vars(mesa), "_name debe seguir siendo atributo de clase")

    def test_valor_stock(self):
        """Ej. 6 · Producto.valor_stock: precio × cantidad"""
        self.assertEqual(ej.Producto("Silla", 45.5, 4).valor_stock(), 182.0)
        self.assertEqual(ej.Producto("Lápiz", 0.1, 3).valor_stock(), 0.3)

    def test_etiquetas_no_compartidas(self):
        """Ej. 6 · Producto.anadir_etiqueta: cada producto tiene su propia lista"""
        mesa = ej.Producto("Mesa", 120.0)
        silla = ej.Producto("Silla", 45.0)
        mesa.anadir_etiqueta("oferta")
        mesa.anadir_etiqueta("oferta")
        self.assertEqual(mesa.etiquetas, ["oferta"])
        self.assertEqual(silla.etiquetas, [], "la lista de etiquetas se comparte entre productos")

    def test_str(self):
        """Ej. 6 · Producto.__str__: texto con el precio a dos decimales"""
        self.assertEqual(str(ej.Producto("Mesa", 120)), "Mesa (120.00 €)")


class TestAlmacen(unittest.TestCase):

    def setUp(self):
        self.almacen = ej.Almacen()
        self.almacen.agregar(ej.Producto("Mesa", 120.0, 2))
        self.almacen.agregar(ej.Producto("Silla", 45.0, 0))
        self.almacen.agregar(ej.Producto("Lámpara", 19.99, 3))

    def test_agregar_y_buscar(self):
        """Ej. 6 · Almacen.agregar y buscar: devuelve el objeto o None"""
        self.assertEqual(len(self.almacen.productos), 3)
        self.assertEqual(self.almacen.buscar("Silla").precio, 45.0)
        self.assertIsNone(self.almacen.buscar("Sofá"))

    def test_valor_total(self):
        """Ej. 6 · Almacen.valor_total: suma del valor de stock"""
        self.assertEqual(self.almacen.valor_total(), 299.97)

    def test_agotados(self):
        """Ej. 6 · Almacen.agotados: nombres de los productos con cantidad 0"""
        self.assertEqual(self.almacen.agotados(), ["Silla"])
