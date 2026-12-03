from modelo.producto import Producto
from modelo.tipo_animal import TipoAnimal

DOSIS_MINIMA = 400
DOSIS_MAXIMA = 600


class Antibiotico(Producto):
    def __init__(self, nombre: str, dosis: float,
                 tipo_animal: TipoAnimal, precio: float) -> None:
        super().__init__(nombre, precio)
        if (isinstance(dosis, bool) or not isinstance(dosis, (int, float))
                or not DOSIS_MINIMA <= dosis <= DOSIS_MAXIMA):
            raise ValueError(
                f"dosis es obligatoria y debe estar entre {DOSIS_MINIMA} y {DOSIS_MAXIMA}")
        if not isinstance(tipo_animal, TipoAnimal):
            raise ValueError("tipo_animal es obligatorio y debe ser un TipoAnimal")
        self._dosis = dosis
        self._tipo_animal = tipo_animal

    @property
    def dosis(self) -> float:
        return self._dosis

    @property
    def tipo_animal(self) -> TipoAnimal:
        return self._tipo_animal
