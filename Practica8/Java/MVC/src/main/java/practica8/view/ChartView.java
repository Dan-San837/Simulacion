package practica8.view;

import java.awt.BasicStroke;
import java.awt.Color;
import java.awt.Font;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.geom.AffineTransform;
import java.awt.image.BufferedImage;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import javax.imageio.ImageIO;
import practica8.model.SimulationResult;

public final class ChartView {
    private static final int WIDTH = 1000;
    private static final int HEIGHT = 620;
    private static final int LEFT = 95;
    private static final int RIGHT = 45;
    private static final int TOP = 75;
    private static final int BOTTOM = 85;
    private static final int BINS = 40;
    private static final Color[] COLORS = {
            new Color(76, 120, 168), new Color(242, 142, 43), new Color(89, 161, 79)
    };
    private final Path outputDirectory;

    public ChartView(Path outputDirectory) {
        this.outputDirectory = outputDirectory;
    }

    public List<String> createCharts(SimulationResult result) throws IOException {
        Files.createDirectories(outputDirectory);
        Path uniformPath = outputDirectory.resolve("uniform_histogram.png");
        Path exponentialPath = outputDirectory.resolve("exponential_fit_lambda_0.5.png");
        Path comparisonPath = outputDirectory.resolve("lambda_comparison.png");
        drawHistogram(uniformPath, result.uniforms(), "Distribucion uniforme U(0, 1)", 0, 1, 1.15, 0.0);
        double maxReference = result.exponentialSamples().get(0.5).stream().mapToDouble(Double::doubleValue).max().orElseThrow();
        drawHistogram(exponentialPath, result.exponentialSamples().get(0.5),
                "Distribucion exponencial (lambda = 0.5)", 0, maxReference, 0.7, 0.5);
        drawLambdaComparison(comparisonPath, result);
        return List.of(uniformPath.toString(), exponentialPath.toString(), comparisonPath.toString());
    }

    private void drawHistogram(Path path, List<Double> values, String title,
                               double minX, double maxX, double maxY, double rate) throws IOException {
        BufferedImage image = createCanvas(title, "Valor x", "Densidad");
        Graphics2D graphics = image.createGraphics();
        configure(graphics);
        int plotWidth = WIDTH - LEFT - RIGHT;
        int plotHeight = HEIGHT - TOP - BOTTOM;
        drawAxes(graphics, minX, maxX, maxY, plotWidth, plotHeight);

        double binWidth = (maxX - minX) / BINS;
        int[] counts = new int[BINS];
        for (double value : values) {
            int bin = Math.min(BINS - 1, (int) ((value - minX) / binWidth));
            if (bin >= 0) {
                counts[bin]++;
            }
        }
        graphics.setColor(new Color(76, 120, 168, 175));
        for (int index = 0; index < BINS; index++) {
            double density = counts[index] / (values.size() * binWidth);
            int barHeight = (int) (density / maxY * plotHeight);
            int x = LEFT + (int) (index / (double) BINS * plotWidth);
            int width = Math.max(1, (int) Math.ceil(plotWidth / (double) BINS));
            graphics.fillRect(x, TOP + plotHeight - barHeight, width, barHeight);
        }

        if (rate > 0) {
            graphics.setColor(new Color(228, 87, 86));
            graphics.setStroke(new BasicStroke(3));
            int previousX = -1;
            int previousY = -1;
            for (int index = 0; index <= 500; index++) {
                double xValue = minX + (maxX - minX) * index / 500.0;
                double density = rate * Math.exp(-rate * xValue);
                int x = LEFT + (int) ((xValue - minX) / (maxX - minX) * plotWidth);
                int y = TOP + plotHeight - (int) (density / maxY * plotHeight);
                if (previousX >= 0) {
                    graphics.drawLine(previousX, previousY, x, y);
                }
                previousX = x;
                previousY = y;
            }
            graphics.setColor(Color.BLACK);
            graphics.drawString("Histograma empirico", LEFT + 20, TOP + 20);
            graphics.setColor(new Color(228, 87, 86));
            graphics.drawLine(LEFT + 10, TOP + 16, LEFT + 40, TOP + 16);
            graphics.setColor(Color.BLACK);
            graphics.drawString("Densidad teorica", LEFT + 190, TOP + 20);
            graphics.setColor(new Color(228, 87, 86));
            graphics.drawLine(LEFT + 180, TOP + 16, LEFT + 210, TOP + 16);
        } else {
            graphics.setColor(new Color(228, 87, 86));
            int y = TOP + plotHeight - (int) (1 / maxY * plotHeight);
            graphics.setStroke(new BasicStroke(3));
            graphics.drawLine(LEFT, y, LEFT + plotWidth, y);
            graphics.setColor(Color.BLACK);
            graphics.drawString("Histograma", LEFT + 20, TOP + 20);
            graphics.setColor(new Color(228, 87, 86));
            graphics.drawLine(LEFT + 10, TOP + 16, LEFT + 40, TOP + 16);
            graphics.setColor(Color.BLACK);
            graphics.drawString("Densidad teorica = 1", LEFT + 120, TOP + 20);
            graphics.setColor(new Color(228, 87, 86));
            graphics.drawLine(LEFT + 110, TOP + 16, LEFT + 140, TOP + 16);
        }
        graphics.dispose();
        ImageIO.write(image, "png", path.toFile());
    }

    private void drawLambdaComparison(Path path, SimulationResult result) throws IOException {
        BufferedImage image = createCanvas("Comparacion de distribuciones exponenciales", "Valor x", "Densidad");
        Graphics2D graphics = image.createGraphics();
        configure(graphics);
        double maxX = 5;
        double maxY = 2.2;
        int plotWidth = WIDTH - LEFT - RIGHT;
        int plotHeight = HEIGHT - TOP - BOTTOM;
        drawAxes(graphics, 0, maxX, maxY, plotWidth, plotHeight);
        Graphics2D clipped = (Graphics2D) graphics.create();
        clipped.clipRect(LEFT, TOP, plotWidth, plotHeight);

        int colorIndex = 0;
        for (Map.Entry<Double, List<Double>> entry : result.exponentialSamples().entrySet()) {
            double rate = entry.getKey();
            int[] counts = new int[BINS];
            double binWidth = maxX / BINS;
            for (double value : entry.getValue()) {
                if (value < maxX) {
                    counts[(int) (value / binWidth)]++;
                }
            }
            Color color = COLORS[colorIndex++ % COLORS.length];
            clipped.setColor(new Color(color.getRed(), color.getGreen(), color.getBlue(), 80));
            for (int index = 0; index < BINS; index++) {
                double density = counts[index] / (entry.getValue().size() * binWidth);
                int barHeight = (int) (density / maxY * plotHeight);
                int x = LEFT + (int) (index / (double) BINS * plotWidth);
                int width = Math.max(1, (int) Math.ceil(plotWidth / (double) BINS));
                clipped.fillRect(x, TOP + plotHeight - barHeight, width, barHeight);
            }
            clipped.setColor(color);
            clipped.setStroke(new BasicStroke(2.5f));
            int previousX = -1;
            int previousY = -1;
            for (int index = 0; index <= 500; index++) {
                double xValue = maxX * index / 500.0;
                double density = rate * Math.exp(-rate * xValue);
                int x = LEFT + (int) (xValue / maxX * plotWidth);
                int y = TOP + plotHeight - (int) (density / maxY * plotHeight);
                if (previousX >= 0) {
                    clipped.drawLine(previousX, previousY, x, y);
                }
                previousX = x;
                previousY = y;
            }
        }
        clipped.dispose();

        colorIndex = 0;
        int legendY = TOP + 20;
        for (double rate : result.exponentialSamples().keySet()) {
            Color color = COLORS[colorIndex++ % COLORS.length];
            int legendX = LEFT + (colorIndex - 1) * 260;
            graphics.setColor(color);
            graphics.fillRect(legendX, legendY - 10, 14, 14);
            graphics.setColor(Color.BLACK);
            graphics.drawString("Histograma y teorica lambda = " + rate, legendX + 20, legendY + 2);
        }
        graphics.dispose();
        ImageIO.write(image, "png", path.toFile());
    }

    private BufferedImage createCanvas(String title, String xLabel, String yLabel) {
        BufferedImage image = new BufferedImage(WIDTH, HEIGHT, BufferedImage.TYPE_INT_RGB);
        Graphics2D graphics = image.createGraphics();
        configure(graphics);
        graphics.setColor(Color.WHITE);
        graphics.fillRect(0, 0, WIDTH, HEIGHT);
        graphics.setColor(Color.BLACK);
        graphics.setFont(new Font(Font.SANS_SERIF, Font.BOLD, 20));
        graphics.drawString(title, LEFT, 38);
        graphics.setFont(new Font(Font.SANS_SERIF, Font.PLAIN, 14));
        graphics.drawString(xLabel, LEFT + (WIDTH - LEFT - RIGHT) / 2 - 20, HEIGHT - 25);
        AffineTransform original = graphics.getTransform();
        graphics.rotate(-Math.PI / 2);
        graphics.drawString(yLabel, -HEIGHT / 2 - 25, 28);
        graphics.setTransform(original);
        graphics.dispose();
        return image;
    }

    private void drawAxes(Graphics2D graphics, double minX, double maxX, double maxY,
                          int plotWidth, int plotHeight) {
        graphics.setColor(Color.BLACK);
        graphics.drawLine(LEFT, TOP, LEFT, TOP + plotHeight);
        graphics.drawLine(LEFT, TOP + plotHeight, LEFT + plotWidth, TOP + plotHeight);
        graphics.setFont(new Font(Font.SANS_SERIF, Font.PLAIN, 12));
        for (int tick = 0; tick <= 5; tick++) {
            int x = LEFT + tick * plotWidth / 5;
            double value = minX + (maxX - minX) * tick / 5.0;
            graphics.drawLine(x, TOP + plotHeight, x, TOP + plotHeight + 5);
            graphics.drawString(String.format("%.1f", value), x - 12, TOP + plotHeight + 22);
            double yValue = maxY * tick / 5.0;
            int y = TOP + plotHeight - tick * plotHeight / 5;
            graphics.setColor(new Color(225, 225, 225));
            graphics.drawLine(LEFT, y, LEFT + plotWidth, y);
            graphics.setColor(Color.BLACK);
            graphics.drawString(String.format("%.2f", yValue), LEFT - 48, y + 4);
        }
    }

    private void configure(Graphics2D graphics) {
        graphics.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        graphics.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
    }
}
