from modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion: int, valor: float,
                 periodo_carencia: int) -> None:
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        self._periodo_carencia = self._validar_entero(
            periodo_carencia, "periodo_carencia", 0)

    @property
    def periodo_carencia(self) -> int:
        return self._periodo_carencia
