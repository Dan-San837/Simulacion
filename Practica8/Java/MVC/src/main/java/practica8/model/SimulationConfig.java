package practica8.model;

import java.util.List;

public record SimulationConfig(int sampleSize, List<Double> lambdas, long seed) {
    public SimulationConfig {
        if (sampleSize <= 0) {
            throw new IllegalArgumentException("El tamaño de muestra debe ser mayor que cero.");
        }
        if (lambdas == null || lambdas.isEmpty() || lambdas.stream().anyMatch(rate -> rate == null || rate <= 0)) {
            throw new IllegalArgumentException("Todas las tasas lambda deben ser mayores que cero.");
        }
        lambdas = List.copyOf(lambdas);
    }

    public static SimulationConfig defaults() {
        return new SimulationConfig(10_000, List.of(0.5, 1.0, 2.0), 42L);
    }
}
