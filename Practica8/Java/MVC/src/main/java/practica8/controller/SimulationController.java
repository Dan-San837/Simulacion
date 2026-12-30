package practica8.controller;

import java.io.IOException;
import java.util.List;
import practica8.model.SimulationConfig;
import practica8.model.SimulationResult;
import practica8.model.SimulationService;
import practica8.view.ChartView;
import practica8.view.ConsoleView;

public final class SimulationController {
    private final SimulationService simulationService;
    private final ConsoleView consoleView;
    private final ChartView chartView;

    public SimulationController(SimulationService simulationService, ConsoleView consoleView, ChartView chartView) {
        this.simulationService = simulationService;
        this.consoleView = consoleView;
        this.chartView = chartView;
    }

    public void run() throws IOException {
        SimulationResult result = simulationService.run();
        consoleView.showResults(result);
        List<String> graphPaths = chartView.createCharts(result);
        consoleView.showGraphPaths(graphPaths);
    }

    public static SimulationController createDefault(java.nio.file.Path outputDirectory) {
        return new SimulationController(
                new SimulationService(SimulationConfig.defaults()),
                new ConsoleView(),
                new ChartView(outputDirectory));
    }
}
