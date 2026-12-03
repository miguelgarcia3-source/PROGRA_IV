from modelo.producto import Producto


class DetalleFactura:
    """Relaciona un producto con la cantidad comprada en una factura."""

    def __init__(self, producto: Producto, cantidad: int) -> None:
        if not isinstance(producto, Producto):
            raise ValueError("producto es obligatorio y debe ser un Producto")
        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("cantidad es obligatoria y debe ser un entero mayor que 0")

        self._producto = producto
        self._cantidad = cantidad

    @property
    def producto(self) -> Producto:
        return self._producto

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @property
    def subtotal(self) -> float:
        return self._producto.precio * self._cantidad
