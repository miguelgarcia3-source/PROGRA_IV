import unittest
from datetime import date

from modelo.control_fertilizantes import ControlFertilizantes
from modelo.producto import Producto
from modelo.producto_control import ProductoControl


class TestControlFertilizantes(unittest.TestCase):
    def setUp(self):
        self.fecha = date(2023, 4, 1)
        self.fertilizante = ControlFertilizantes(
            "ICA-789", "Urea", 30, 60000, self.fecha)

    def test_creacion_valida(self):
        self.assertEqual(self.fertilizante.fecha_ultima_aplicacion, self.fecha)

    def test_herencia(self):
        self.assertIsInstance(self.fertilizante, ProductoControl)
        self.assertIsInstance(self.fertilizante, Producto)

    def test_atributos_heredados(self):
        self.assertEqual(self.fertilizante.registro_ica, "ICA-789")
        self.assertEqual(self.fertilizante.nombre, "Urea")
        self.assertEqual(self.fertilizante.precio, 60000)

    def test_fecha_invalida(self):
        for invalido in (None, "2023-04-01", 20230401):
            with self.assertRaises(ValueError):
                ControlFertilizantes("ICA-789", "Urea", 30, 60000, invalido)


if __name__ == "__main__":
    unittest.main()
