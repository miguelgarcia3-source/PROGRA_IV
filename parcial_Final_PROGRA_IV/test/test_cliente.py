import unittest

from modelo.cliente import Cliente


class TestCliente(unittest.TestCase):
    def test_creacion_valida(self):
        cliente = Cliente("Ana Pérez", "123456")
        self.assertEqual(cliente.nombre, "Ana Pérez")
        self.assertEqual(cliente.cedula, "123456")
        self.assertEqual(cliente.facturas, ())

    def test_datos_obligatorios(self):
        for nombre, cedula in (("", "123"), ("Ana", ""), (None, "123"), ("Ana", None)):
            with self.subTest(nombre=nombre, cedula=cedula):
                with self.assertRaises(ValueError):
                    Cliente(nombre, cedula)

    def test_historial_no_se_puede_modificar_desde_la_propiedad(self):
        cliente = Cliente("Ana", "123")
        self.assertIsInstance(cliente.facturas, tuple)


if __name__ == "__main__":
    unittest.main()
