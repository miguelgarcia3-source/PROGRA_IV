import unittest

from modelo.detalle_factura import DetalleFactura
from modelo.control_plagas import ControlPlagas


class TestDetalleFactura(unittest.TestCase):
    def test_subtotal(self):
        producto = ControlPlagas("ICA-1", "Insecticida", 15, 12000, 5)
        detalle = DetalleFactura(producto, 3)
        self.assertEqual(detalle.producto, producto)
        self.assertEqual(detalle.cantidad, 3)
        self.assertEqual(detalle.subtotal, 36000)

    def test_producto_y_cantidad_obligatorios(self):
        producto = ControlPlagas("ICA-1", "Insecticida", 15, 12000, 5)
        for cantidad in (0, -1, 1.5, True, None):
            with self.subTest(cantidad=cantidad):
                with self.assertRaises(ValueError):
                    DetalleFactura(producto, cantidad)
        with self.assertRaises(ValueError):
            DetalleFactura(None, 1)


if __name__ == "__main__":
    unittest.main()
