package practica8.model;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;

public final class SimulationService {
    private final SimulationConfig config;

    public SimulationService(SimulationConfig config) {
        this.config = config;
    }

    public SimulationResult run() {
        Random random = new Random(config.seed());
        List<Double> uniforms = new ArrayList<>(config.sampleSize());
        for (int index = 0; index < config.sampleSize(); index++) {
            uniforms.add(random.nextDouble());
        }

        Map<Double, List<Double>> samplesByLambda = new LinkedHashMap<>();
        Map<Double, DescriptiveStatistics> statisticsByLambda = new LinkedHashMap<>();
        for (double rate : config.lambdas()) {
            List<Double> samples = uniforms.stream()
                    .map(value -> -Math.log1p(-value) / rate)
                    .toList();
            samplesByLambda.put(rate, samples);
            statisticsByLambda.put(rate, DescriptiveStatistics.from(samples));
        }
        return new SimulationResult(
                uniforms,
                samplesByLambda,
                DescriptiveStatistics.from(uniforms),
                statisticsByLambda);
    }
}
