"""Coordinacion entre el modelo, la consola y las graficas."""

from pathlib import Path
from typing import Protocol, Sequence

from simulacion.modelo import Distribucion, ResultadoSimulacion


class Simulador(Protocol):
    def simular(
        self, cantidad: int, distribucion: Distribucion
    ) -> ResultadoSimulacion: ...


class Vista(Protocol):
    def mostrar_resultados(self, resultados: list[ResultadoSimulacion]) -> None: ...

    def guardar_grafica(
        self,
        resultado: ResultadoSimulacion,
        directorio: Path,
        formato: str,
    ) -> Path: ...


class ControladorSimulacion:
    """Ejecuta cada escenario y delega su presentacion a la vista."""

    def __init__(
        self,
        simulador: Simulador,
        vista: Vista,
    ) -> None:
        self._simulador = simulador
        self._vista = vista

    def ejecutar(
        self,
        distribuciones: Sequence[Distribucion],
        cantidades: Sequence[int],
        directorio_salida: Path,
        formato: str,
    ) -> list[ResultadoSimulacion]:
        resultados: list[ResultadoSimulacion] = []
        for distribucion in distribuciones:
            for cantidad in cantidades:
                resultado = self._simulador.simular(cantidad, distribucion)
                resultados.append(resultado)
                self._vista.guardar_grafica(
                    resultado, directorio_salida, formato
                )

        self._vista.mostrar_resultados(resultados)
        return resultados
