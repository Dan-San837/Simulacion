"""Human-readable console reports."""

from MVC.model.simulation import SimulationResult


class ConsoleView:
    def show_results(self, result: SimulationResult) -> None:
        print("=" * 82)
        print("SIMULACION: TRANSFORMADA INVERSA")
        print("=" * 82)
        print(f"Muestra generada: {len(result.uniforms):,} observaciones")
        print("\n[1] DISTRIBUCION UNIFORME U(0, 1)")
        print(f"  Media experimental    : {result.uniform_statistics.mean:12.6f}")
        print(f"  Varianza experimental : {result.uniform_statistics.variance:12.6f}")
        print("\n[2] PRIMEROS 10 VALORES EXPONENCIALES (lambda = 0.5)")
        reference_samples = result.exponential_samples[0.5]
        print("  " + "  ".join(f"{value:9.4f}" for value in reference_samples[:10]))
        print(f"  Total generado: {len(reference_samples):,}")
        print("\n[3] COMPARACION DE ESTADISTICAS")
        print(
            f"{'Lambda':>8} {'Media teorica':>16} {'Media experimental':>20} "
            f"{'Var. teorica':>16} {'Var. experimental':>20} "
            f"{'Error media (%)':>17} {'Error var. (%)':>16}"
        )
        print("-" * 119)
        for rate, stats in result.exponential_statistics.items():
            theoretical_mean = 1 / rate
            theoretical_variance = 1 / (rate**2)
            mean_error = abs(stats.mean - theoretical_mean) / theoretical_mean * 100
            variance_error = (
                abs(stats.variance - theoretical_variance)
                / theoretical_variance
                * 100
            )
            print(
                f"{rate:8.2f} {theoretical_mean:16.6f} {stats.mean:20.6f} "
                f"{theoretical_variance:16.6f} {stats.variance:20.6f} "
                f"{mean_error:17.4f} {variance_error:16.4f}"
            )
        print("=" * 82)

    @staticmethod
    def show_graph_paths(paths: tuple[str, ...]) -> None:
        print("\n[4] GRAFICAS PNG GENERADAS")
        for path in paths:
            print(f"  - {path}")
