"""PNG plots for empirical and theoretical distributions."""

from pathlib import Path
import math

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from MVC.model.simulation import SimulationResult


class ChartView:
    def __init__(self, output_directory: Path) -> None:
        self._output_directory = output_directory

    def create_charts(self, result: SimulationResult) -> tuple[str, ...]:
        self._output_directory.mkdir(parents=True, exist_ok=True)
        paths = (
            self._uniform_histogram(result),
            self._exponential_fit(result, 0.5),
            self._lambda_comparison(result),
        )
        return tuple(str(path) for path in paths)

    def _uniform_histogram(self, result: SimulationResult) -> Path:
        path = self._output_directory / "uniform_histogram.png"
        figure, axis = plt.subplots(figsize=(9, 5))
        axis.hist(result.uniforms, bins=40, density=True, color="#4C78A8", edgecolor="white")
        axis.axhline(1, color="#E45756", linewidth=2, label="Densidad teórica = 1")
        axis.set(title="Distribución uniforme U(0, 1)", xlabel="Valor U", ylabel="Densidad")
        axis.legend()
        axis.grid(axis="y", alpha=0.25)
        figure.tight_layout()
        figure.savefig(path, dpi=150)
        plt.close(figure)
        return path

    def _exponential_fit(self, result: SimulationResult, rate: float) -> Path:
        path = self._output_directory / f"exponential_fit_lambda_{rate:g}.png"
        samples = result.exponential_samples[rate]
        figure, axis = plt.subplots(figsize=(9, 5))
        axis.hist(samples, bins=50, density=True, color="#72B7B2", alpha=0.75, label="Histograma empírico")
        x_values = [index * max(samples) / 500 for index in range(501)]
        density = [rate * math.exp(-rate * value) for value in x_values]
        axis.plot(x_values, density, color="#E45756", linewidth=2, label="Densidad teórica")
        axis.set(
            title=f"Distribución exponencial (lambda = {rate:g})",
            xlabel="Valor x",
            ylabel="Densidad",
            xlim=(0, max(samples)),
        )
        axis.legend()
        axis.grid(axis="y", alpha=0.25)
        figure.tight_layout()
        figure.savefig(path, dpi=150)
        plt.close(figure)
        return path

    def _lambda_comparison(self, result: SimulationResult) -> Path:
        path = self._output_directory / "lambda_comparison.png"
        figure, axis = plt.subplots(figsize=(9, 5))
        for rate, samples in result.exponential_samples.items():
            axis.hist(
                samples,
                bins=50,
                range=(0, 5),
                weights=[10 / len(samples)] * len(samples),
                histtype="step",
                linewidth=1.5,
                label=f"Histograma lambda = {rate:g}",
            )
            x_values = [index * 5 / 500 for index in range(501)]
            density = [rate * math.exp(-rate * value) for value in x_values]
            axis.plot(x_values, density, linewidth=1.5, label=f"Teórica lambda = {rate:g}")
        axis.set(
            title="Comparación de distribuciones exponenciales",
            xlabel="Valor x",
            ylabel="Densidad",
            xlim=(0, 5),
        )
        axis.legend(ncol=2, fontsize=8)
        axis.grid(axis="y", alpha=0.25)
        figure.tight_layout()
        figure.savefig(path, dpi=150)
        plt.close(figure)
        return path
