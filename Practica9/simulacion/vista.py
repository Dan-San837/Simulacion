"""Presentacion de resultados y generacion de graficas."""

from itertools import groupby
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from simulacion.modelo import ResultadoSimulacion


class VistaConsola:
    

    def mostrar_resultados(self, resultados: list[ResultadoSimulacion]) -> None:
        grupos = groupby(
            resultados, key=lambda resultado: resultado.distribucion.identificador
        )
        for _, grupo in grupos:
            simulaciones = list(grupo)
            distribucion = simulaciones[0].distribucion
            print(f"\n{distribucion.nombre} ({distribucion.formula})")
            print(
                f"{'Candidatos':>12} | {'Aceptados':>9} | {'Rechazados':>10} | "
                f"{'Eficiencia':>10} | {'Teorica':>8} | {'Diferencia':>10}"
            )
            print("-" * 81)
            for resultado in simulaciones:
                eficiencia = resultado.eficiencia * 100
                teorica = distribucion.eficiencia_teorica * 100
                diferencia = eficiencia - teorica
                print(
                    f"{resultado.candidatos:12,d} | {resultado.aceptados:9,d} | "
                    f"{resultado.rechazados:10,d} | {eficiencia:9.2f}% | "
                    f"{teorica:7.2f}% | {diferencia:+9.2f}%"
                )

    def guardar_grafica(
        self,
        resultado: ResultadoSimulacion,
        directorio: Path,
        formato: str,
    ) -> Path:
        directorio.mkdir(parents=True, exist_ok=True)
        nombre_archivo = (
            f"{resultado.distribucion.identificador}_"
            f"{resultado.candidatos}.{formato}"
        )
        destino = directorio / nombre_archivo
        figura = self._crear_figura(resultado)
        figura.savefig(destino, format=formato, dpi=150, bbox_inches="tight")
        plt.close(figura)
        print(f"Grafica guardada en: {destino}")
        return destino

    @staticmethod
    def _crear_figura(resultado: ResultadoSimulacion) -> Figure:
        figura, (eje_curva, eje_histograma) = plt.subplots(
            1, 2, figsize=(11, 4.5), constrained_layout=True
        )
        distribucion = resultado.distribucion
        paso = 1 / 200
        valores_x = [i * paso for i in range(201)]
        valores_y = [distribucion.densidad(x) for x in valores_x]

        eje_curva.plot(valores_x, valores_y, color="tab:blue", linewidth=2)
        eje_curva.set(
            title=f"Curva de {distribucion.formula}",
            xlabel="x",
            ylabel="f(x)",
            xlim=(0, 1),
        )
        eje_curva.grid(alpha=0.25)

        eje_histograma.hist(
            resultado.muestras_aceptadas,
            bins=30,
            range=(0, 1),
            density=True,
            color="tab:orange",
            edgecolor="white",
            alpha=0.8,
            label="Muestras aceptadas",
        )
        eje_histograma.plot(
            valores_x,
            valores_y,
            color="tab:blue",
            linewidth=2,
            label="Densidad teorica",
        )
        eje_histograma.set(
            title=f"Histograma de {resultado.aceptados:,} aceptados",
            xlabel="x",
            ylabel="Densidad",
            xlim=(0, 1),
        )
        eje_histograma.legend()
        eje_histograma.grid(alpha=0.25)
        figura.suptitle(f"{distribucion.nombre} — N = {resultado.candidatos:,}")
        return figura
