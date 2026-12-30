"""Coordinates simulation, reporting, and chart generation."""

from pathlib import Path

from MVC.model.simulation import SimulationConfig, SimulationService
from MVC.view.chart_view import ChartView
from MVC.view.console_view import ConsoleView


class SimulationController:
    def __init__(
        self,
        simulation_service: SimulationService,
        console_view: ConsoleView,
        chart_view: ChartView,
    ) -> None:
        self._simulation_service = simulation_service
        self._console_view = console_view
        self._chart_view = chart_view

    def run(self) -> None:
        result = self._simulation_service.run()
        self._console_view.show_results(result)
        paths = self._chart_view.create_charts(result)
        self._console_view.show_graph_paths(paths)


def build_controller(output_directory: Path) -> SimulationController:
    return SimulationController(
        SimulationService(SimulationConfig()),
        ConsoleView(),
        ChartView(output_directory),
    )
