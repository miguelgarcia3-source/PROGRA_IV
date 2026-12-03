import unittest

from modelo.producto import Producto


class TestProducto(unittest.TestCase):
    def test_no_se_puede_instanciar(self):
        with self.assertRaises(TypeError):
            Producto("Algo", 1000)


if __name__ == "__main__":
    unittest.main()
