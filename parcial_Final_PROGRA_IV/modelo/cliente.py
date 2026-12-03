class Cliente:
    """Representa un cliente y mantiene su historial de facturas."""

    def __init__(self, nombre: str, cedula: str) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("nombre es obligatorio y debe ser texto no vacío")
        if not isinstance(cedula, str) or not cedula.strip():
            raise ValueError("cedula es obligatoria y debe ser texto no vacío")

        self._nombre = nombre.strip()
        self._cedula = cedula.strip()
        self._facturas = []

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def cedula(self) -> str:
        return self._cedula

    @property
    def facturas(self) -> tuple:
        """Devuelve una vista inmodificable del historial."""
        return tuple(self._facturas)

    def _registrar_factura(self, factura) -> None:
        if factura in self._facturas:
            raise ValueError("la factura ya está registrada para este cliente")
        self._facturas.append(factura)
