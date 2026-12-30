"""Modelo del metodo de aceptacion-rechazo y sus distribuciones objetivo."""

from dataclasses import dataclass
from random import Random
from typing import Callable, Protocol


class GeneradorAleatorio(Protocol):
    """Interfaz minima requerida para generar valores uniformes."""

    def random(self) -> float: ...


@dataclass(frozen=True)
class Distribucion:
    """Distribucion objetivo con propuesta uniforme en [0, 1]."""

    identificador: str
    nombre: str
    formula: str
    constante_aceptacion: float
    densidad: Callable[[float], float]

    @property
    def eficiencia_teorica(self) -> float:
        return 1 / self.constante_aceptacion


DISTRIBUCIONES = {
    "lineal": Distribucion(
        identificador="lineal",
        nombre="Distribucion objetivo f(x) = 2x",
        formula="f(x) = 2x",
        constante_aceptacion=2,
        densidad=lambda x: 2 * x,
    ),
    "cuadratica": Distribucion(
        identificador="cuadratica",
        nombre="Distribucion objetivo f(x) = 3x^2",
        formula="f(x) = 3x^2",
        constante_aceptacion=3,
        densidad=lambda x: 3 * x**2,
    ),
}


@dataclass(frozen=True)
class ResultadoSimulacion:
    

    distribucion: Distribucion
    candidatos: int
    muestras_aceptadas: tuple[float, ...]

    @property
    def aceptados(self) -> int:
        return len(self.muestras_aceptadas)

    @property
    def rechazados(self) -> int:
        return self.candidatos - self.aceptados

    @property
    def eficiencia(self) -> float:
        return self.aceptados / self.candidatos


class SimuladorAceptacionRechazo:
    

    def __init__(self, generador: GeneradorAleatorio | None = None) -> None:
        self._generador = generador if generador is not None else Random()

    def simular(
        self, cantidad: int, distribucion: Distribucion
    ) -> ResultadoSimulacion:
        if cantidad <= 0:
            raise ValueError("La cantidad de candidatos debe ser mayor que cero.")

        aceptadas: list[float] = []
        for _ in range(cantidad):
            x = self._generador.random()
            u = self._generador.random()
            f_x = distribucion.densidad(x)
            g_x = 1
            razon_aceptacion = f_x / (distribucion.constante_aceptacion * g_x)

            if u <= razon_aceptacion:
                aceptadas.append(x)

        return ResultadoSimulacion(
            distribucion=distribucion,
            candidatos=cantidad,
            muestras_aceptadas=tuple(aceptadas),
        )
