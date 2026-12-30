package practica8.model;

import java.util.List;

public record DescriptiveStatistics(double mean, double variance) {
    public static DescriptiveStatistics from(List<Double> values) {
        if (values == null || values.isEmpty()) {
            throw new IllegalArgumentException("No se pueden calcular estadísticas de una muestra vacía.");
        }
        double mean = values.stream().mapToDouble(Double::doubleValue).average().orElseThrow();
        double variance = values.stream().mapToDouble(value -> Math.pow(value - mean, 2)).average().orElseThrow();
        return new DescriptiveStatistics(mean, variance);
    }
}
