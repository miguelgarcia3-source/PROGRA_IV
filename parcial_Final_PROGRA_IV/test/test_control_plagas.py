import unittest

from modelo.control_plagas import ControlPlagas
from modelo.producto import Producto
from modelo.producto_control import ProductoControl


class TestControlPlagas(unittest.TestCase):
    def setUp(self):
        self.plaga = ControlPlagas("ICA-456", "Insecticida", 30, 40000, 7)

    def test_creacion_valida(self):
        self.assertEqual(self.plaga.periodo_carencia, 7)

    def test_herencia(self):
        self.assertIsInstance(self.plaga, ProductoControl)
        self.assertIsInstance(self.plaga, Producto)

    def test_atributos_heredados(self):
        self.assertEqual(self.plaga.registro_ica, "ICA-456")
        self.assertEqual(self.plaga.nombre, "Insecticida")
        self.assertEqual(self.plaga.frecuencia_aplicacion, 30)
        self.assertEqual(self.plaga.precio, 40000)

    def test_periodo_carencia_invalido(self):
        for invalido in (None, -1, 2.5, "7"):
            with self.assertRaises(ValueError):
                ControlPlagas("ICA-456", "Insecticida", 30, 40000, invalido)

    def test_hereda_validaciones_del_padre(self):
        with self.assertRaises(ValueError):
            ControlPlagas("", "Insecticida", 30, 40000, 7)


if __name__ == "__main__":
    unittest.main()
