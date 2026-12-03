import unittest
from datetime import date

from modelo.cliente import Cliente
from modelo.control_plagas import ControlPlagas
from modelo.antibiotico import Antibiotico
from modelo.tipo_animal import TipoAnimal
from modelo.detalle_factura import DetalleFactura
from modelo.factura import Factura


class TestFactura(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("Ana Pérez", "123456")
        plaguicida = ControlPlagas("ICA-1", "Insecticida", 15, 12000, 5)
        antibiotico = Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINO, 35000)
        self.detalles = (
            DetalleFactura(plaguicida, 2),
            DetalleFactura(antibiotico, 1),
        )

    def test_creacion_y_total(self):
        factura = Factura(self.cliente, date(2026, 12, 2), self.detalles)
        self.assertEqual(factura.valor_total, 59000)
        self.assertEqual(factura.fecha, date(2026, 12, 2))
        self.assertEqual(factura.cliente, self.cliente)
        self.assertEqual(len(factura.detalles), 2)

    def test_factura_se_agrega_al_historial_del_cliente(self):
        factura = Factura(self.cliente, date(2026, 12, 2), self.detalles)
        self.assertIn(factura, self.cliente.facturas)

    def test_un_cliente_puede_tener_varias_facturas(self):
        primera = Factura(self.cliente, date(2026, 12, 1), self.detalles)
        segunda = Factura(self.cliente, date(2026, 12, 2), self.detalles)
        self.assertEqual(self.cliente.facturas, (primera, segunda))

    def test_datos_obligatorios(self):
        with self.assertRaises(ValueError):
            Factura(None, date(2026, 12, 2), self.detalles)
        with self.assertRaises(ValueError):
            Factura(self.cliente, None, self.detalles)
        with self.assertRaises(ValueError):
            Factura(self.cliente, date(2026, 12, 2), ())
        with self.assertRaises(ValueError):
            Factura(self.cliente, date(2026, 12, 2), (object(),))


if __name__ == "__main__":
    unittest.main()
