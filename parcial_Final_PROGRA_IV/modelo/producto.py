from abc import ABC


class Producto(ABC):
    def __init__(self, nombre: str, precio: float) -> None:
        if type(self) is Producto:
            raise TypeError("Producto es abstracta y no se puede instanciar")
        self._nombre = self._validar_texto(nombre, "nombre")
        self._precio = self._validar_positivo(precio, "precio")

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def precio(self) -> float:
        return self._precio

    @staticmethod
    def _validar_texto(valor: str, campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{campo} es obligatorio y debe ser texto no vacío")
        return valor.strip()

    @staticmethod
    def _validar_positivo(valor: float, campo: str) -> float:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"{campo} es obligatorio y debe ser un número mayor que 0")
        return valor

    @staticmethod
    def _validar_entero(valor: int, campo: str, minimo: int) -> int:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < minimo:
            raise ValueError(f"{campo} es obligatorio y debe ser un entero >= {minimo}")
        return valor
