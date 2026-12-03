from datetime import date

from modelo.cliente import Cliente
from modelo.detalle_factura import DetalleFactura


class Factura:
    """Factura asociada a un cliente y compuesta por detalles de productos."""

    def __init__(self, cliente: Cliente, fecha: date, detalles) -> None:
        if not isinstance(cliente, Cliente):
            raise ValueError("cliente es obligatorio y debe ser un Cliente")
        if not isinstance(fecha, date):
            raise ValueError("fecha es obligatoria y debe ser una fecha")

        try:
            detalles_validos = tuple(detalles)
        except TypeError:
            raise ValueError("detalles debe ser una colección de DetalleFactura") from None

        if not detalles_validos:
            raise ValueError("la factura debe contener al menos un producto")
        if any(not isinstance(detalle, DetalleFactura) for detalle in detalles_validos):
            raise ValueError("todos los elementos deben ser DetalleFactura")

        self._cliente = cliente
        self._fecha = fecha
        self._detalles = detalles_validos
        cliente._registrar_factura(self)

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def fecha(self) -> date:
        return self._fecha

    @property
    def detalles(self) -> tuple:
        return self._detalles

    @property
    def valor_total(self) -> float:
        return sum(detalle.subtotal for detalle in self._detalles)
