package practica8.model;

import java.util.List;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;

public record SimulationResult(
        List<Double> uniforms,
        Map<Double, List<Double>> exponentialSamples,
        DescriptiveStatistics uniformStatistics,
        Map<Double, DescriptiveStatistics> exponentialStatistics) {
    public SimulationResult {
        uniforms = List.copyOf(uniforms);
        exponentialSamples = Collections.unmodifiableMap(new LinkedHashMap<>(exponentialSamples));
        exponentialStatistics = Collections.unmodifiableMap(new LinkedHashMap<>(exponentialStatistics));
    }
}
