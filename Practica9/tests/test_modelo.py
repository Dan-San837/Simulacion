"""Pruebas del algoritmo de aceptacion-rechazo."""

import unittest

from simulacion.modelo import (
    DISTRIBUCIONES,
    SimuladorAceptacionRechazo,
)


class GeneradorDeterminista:
    def __init__(self, valores: list[float]) -> None:
        self._valores = iter(valores)

    def random(self) -> float:
        return next(self._valores)


class SimuladorAceptacionRechazoTests(unittest.TestCase):
    def test_aplica_criterio_de_aceptacion_para_densidad_lineal(self) -> None:
        generador = GeneradorDeterminista(
            [0.8, 0.7, 0.4, 0.5, 0.2, 0.1]
        )
        resultado = SimuladorAceptacionRechazo(generador).simular(
            3, DISTRIBUCIONES["lineal"]
        )

        self.assertEqual(resultado.muestras_aceptadas, (0.8, 0.2))
        self.assertEqual(resultado.aceptados, 2)
        self.assertEqual(resultado.rechazados, 1)
        self.assertAlmostEqual(resultado.eficiencia, 2 / 3)

    def test_aplica_criterio_de_aceptacion_para_densidad_cuadratica(self) -> None:
        generador = GeneradorDeterminista([0.8, 0.7, 0.5, 0.2])
        resultado = SimuladorAceptacionRechazo(generador).simular(
            2, DISTRIBUCIONES["cuadratica"]
        )

        self.assertEqual(resultado.muestras_aceptadas, (0.5,))
        self.assertEqual(resultado.rechazados, 1)

    def test_rechaza_cantidad_de_candidatos_no_positiva(self) -> None:
        simulador = SimuladorAceptacionRechazo(GeneradorDeterminista([]))

        with self.assertRaises(ValueError):
            simulador.simular(0, DISTRIBUCIONES["lineal"])

    def test_eficiencias_teoricas(self) -> None:
        self.assertEqual(DISTRIBUCIONES["lineal"].eficiencia_teorica, 0.5)
        self.assertAlmostEqual(
            DISTRIBUCIONES["cuadratica"].eficiencia_teorica, 1 / 3
        )


if __name__ == "__main__":
    unittest.main()
