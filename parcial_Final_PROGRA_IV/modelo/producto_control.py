from modelo.producto import Producto


class ProductoControl(Producto):
    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion: int, valor: float) -> None:
        super().__init__(nombre, valor)
        self._registro_ica = self._validar_texto(registro_ica, "registro_ica")
        self._frecuencia_aplicacion = self._validar_entero(
            frecuencia_aplicacion, "frecuencia_aplicacion", 1)

    @property
    def registro_ica(self) -> str:
        return self._registro_ica

    @property
    def frecuencia_aplicacion(self) -> int:
        return self._frecuencia_aplicacion
