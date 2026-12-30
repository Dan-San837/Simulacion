package practica8.view;

import java.util.List;
import java.util.Locale;
import java.util.Map;
import practica8.model.DescriptiveStatistics;
import practica8.model.SimulationResult;

public final class ConsoleView {
    public void showResults(SimulationResult result) {
        System.out.println("=".repeat(130));
        System.out.println("SIMULACION: TRANSFORMADA INVERSA");
        System.out.println("=".repeat(130));
        System.out.printf(Locale.ROOT, "Muestra generada: %,d observaciones%n", result.uniforms().size());
        System.out.println("\n[1] DISTRIBUCION UNIFORME U(0, 1)");
        System.out.printf(Locale.ROOT, "  Media experimental    : %12.6f%n", result.uniformStatistics().mean());
        System.out.printf(Locale.ROOT, "  Varianza experimental : %12.6f%n", result.uniformStatistics().variance());

        List<Double> referenceSamples = result.exponentialSamples().get(0.5);
        System.out.println("\n[2] PRIMEROS 10 VALORES EXPONENCIALES (lambda = 0.5)");
        int displayedValues = Math.min(10, referenceSamples.size());
        for (int index = 0; index < displayedValues; index++) {
            System.out.printf(Locale.ROOT, "%9.4f%s",
                    referenceSamples.get(index), index == displayedValues - 1 ? System.lineSeparator() : "  ");
        }
        System.out.printf(Locale.ROOT, "  Total generado: %,d%n", referenceSamples.size());

        System.out.println("\n[3] COMPARACION DE ESTADISTICAS");
        System.out.printf(Locale.ROOT, "%8s %16s %20s %16s %20s %17s %16s%n",
                "Lambda", "Media teorica", "Media experimental", "Var. teorica",
                "Var. experimental", "Error media (%)", "Error var. (%)");
        System.out.println("-".repeat(119));
        for (Map.Entry<Double, DescriptiveStatistics> entry : result.exponentialStatistics().entrySet()) {
            double rate = entry.getKey();
            DescriptiveStatistics statistics = entry.getValue();
            double theoreticalMean = 1 / rate;
            double theoreticalVariance = 1 / (rate * rate);
            double meanError = Math.abs(statistics.mean() - theoreticalMean) / theoreticalMean * 100;
            double varianceError = Math.abs(statistics.variance() - theoreticalVariance)
                    / theoreticalVariance * 100;
            System.out.printf(Locale.ROOT, "%8.2f %16.6f %20.6f %16.6f %20.6f %17.4f %16.4f%n",
                    rate, theoreticalMean, statistics.mean(), theoreticalVariance,
                    statistics.variance(), meanError, varianceError);
        }
        System.out.println("=".repeat(130));
    }

    public void showGraphPaths(List<String> paths) {
        System.out.println("\n[4] GRAFICAS PNG GENERADAS");
        paths.forEach(path -> System.out.println("  - " + path));
    }
}
