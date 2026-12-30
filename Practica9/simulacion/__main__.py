"""Punto de entrada para ejecutar el simulador desde la consola."""

import argparse
from pathlib import Path
from random import Random

from simulacion.controlador import ControladorSimulacion
from simulacion.modelo import DISTRIBUCIONES, SimuladorAceptacionRechazo
from simulacion.vista import VistaConsola


def _cantidad_positiva(valor: str) -> int:
    cantidad = int(valor)
    if cantidad <= 0:
        raise argparse.ArgumentTypeError("debe ser un entero mayor que cero")
    return cantidad


def _argumentos() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simula el metodo de aceptacion-rechazo."
    )
    parser.add_argument(
        "--distribucion",
        choices=("lineal", "cuadratica", "ambas"),
        default="lineal",
        help="distribucion objetivo; por defecto se usa f(x) = 2x",
    )
    parser.add_argument(
        "--conteos",
        nargs="+",
        type=_cantidad_positiva,
        default=[1000, 5000, 10000],
        metavar="N",
        help="cantidades de candidatos (por defecto: 1000 5000 10000)",
    )
    parser.add_argument(
        "--semilla",
        type=int,
        default=42,
        help="semilla del generador aleatorio (por defecto: 42)",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=Path("graficas"),
        help="directorio donde guardar las graficas",
    )
    parser.add_argument(
        "--formato",
        choices=("png", "jpeg"),
        default="png",
        help="formato de las graficas (por defecto: png)",
    )
    return parser.parse_args()


def main() -> None:
    argumentos = _argumentos()
    if argumentos.distribucion == "ambas":
        distribuciones = list(DISTRIBUCIONES.values())
    else:
        distribuciones = [DISTRIBUCIONES[argumentos.distribucion]]

    controlador = ControladorSimulacion(
        simulador=SimuladorAceptacionRechazo(Random(argumentos.semilla)),
        vista=VistaConsola(),
    )
    controlador.ejecutar(
        distribuciones=distribuciones,
        cantidades=argumentos.conteos,
        directorio_salida=argumentos.salida,
        formato=argumentos.formato,
    )


if __name__ == "__main__":
    main()
