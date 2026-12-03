import unittest

from modelo.producto import Producto
from modelo.producto_control import ProductoControl


class TestProductoControl(unittest.TestCase):
    def setUp(self):
        self.producto = ProductoControl("ICA-123", "Fungicida", 15, 25000)

    def test_creacion_valida(self):
        self.assertEqual(self.producto.registro_ica, "ICA-123")
        self.assertEqual(self.producto.nombre, "Fungicida")
        self.assertEqual(self.producto.frecuencia_aplicacion, 15)
        self.assertEqual(self.producto.precio, 25000)

    def test_es_un_producto(self):
        self.assertIsInstance(self.producto, Producto)

    def test_registro_ica_obligatorio(self):
        for invalido in (None, "", "   "):
            with self.assertRaises(ValueError):
                ProductoControl(invalido, "Fungicida", 15, 25000)

    def test_nombre_obligatorio(self):
        with self.assertRaises(ValueError):
            ProductoControl("ICA-123", "", 15, 25000)

    def test_frecuencia_invalida(self):
        for invalido in (None, 0, -5, 1.5, "15"):
            with self.assertRaises(ValueError):
                ProductoControl("ICA-123", "Fungicida", invalido, 25000)

    def test_valor_invalido(self):
        for invalido in (None, 0, -100, "caro"):
            with self.assertRaises(ValueError):
                ProductoControl("ICA-123", "Fungicida", 15, invalido)


if __name__ == "__main__":
    unittest.main()
