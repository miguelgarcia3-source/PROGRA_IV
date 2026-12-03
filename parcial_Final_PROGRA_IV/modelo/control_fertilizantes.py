from datetime import date

from modelo.producto_control import ProductoControl


class ControlFertilizantes(ProductoControl):
    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion: int, valor: float,
                 fecha_ultima_aplicacion: date) -> None:
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        if not isinstance(fecha_ultima_aplicacion, date):
            raise ValueError("fecha_ultima_aplicacion es obligatoria y debe ser una fecha")
        self._fecha_ultima_aplicacion = fecha_ultima_aplicacion

    @property
    def fecha_ultima_aplicacion(self) -> date:
        return self._fecha_ultima_aplicacion
