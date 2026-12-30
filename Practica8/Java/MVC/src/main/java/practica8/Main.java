package practica8;

import java.io.IOException;
import java.nio.file.Path;
import practica8.controller.SimulationController;

public final class Main {
    private Main() {
    }

    public static void main(String[] args) throws IOException {
        Path outputDirectory = Path.of("MVC", "outputs");
        SimulationController.createDefault(outputDirectory).run();
    }
}
