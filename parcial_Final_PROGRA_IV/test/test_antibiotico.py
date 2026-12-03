import unittest

from modelo.antibiotico import Antibiotico
from modelo.producto import Producto
from modelo.tipo_animal import TipoAnimal


class TestAntibiotico(unittest.TestCase):
    def setUp(self):
        self.antibiotico = Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINO, 35000)

    def test_creacion_valida(self):
        self.assertEqual(self.antibiotico.nombre, "Oxitetraciclina")
        self.assertEqual(self.antibiotico.dosis, 500)
        self.assertEqual(self.antibiotico.tipo_animal, TipoAnimal.BOVINO)
        self.assertEqual(self.antibiotico.precio, 35000)

    def test_es_un_producto(self):
        self.assertIsInstance(self.antibiotico, Producto)

    def test_dosis_en_los_limites(self):
        self.assertEqual(Antibiotico("A", 400, TipoAnimal.PORCINO, 1).dosis, 400)
        self.assertEqual(Antibiotico("A", 600, TipoAnimal.CAPRINO, 1).dosis, 600)

    def test_dosis_fuera_de_rango(self):
        for invalida in (399, 601, 0, -500, None, "500"):
            with self.assertRaises(ValueError):
                Antibiotico("A", invalida, TipoAnimal.BOVINO, 1000)

    def test_tipo_animal_invalido(self):
        for invalido in (None, "Bovino"):
            with self.assertRaises(ValueError):
                Antibiotico("A", 500, invalido, 1000)

    def test_nombre_y_precio_obligatorios(self):
        with self.assertRaises(ValueError):
            Antibiotico("", 500, TipoAnimal.BOVINO, 1000)
        with self.assertRaises(ValueError):
            Antibiotico("A", 500, TipoAnimal.BOVINO, 0)


if __name__ == "__main__":
    unittest.main()
