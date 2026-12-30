"""Application entry point for the Python MVC implementation."""

from pathlib import Path

from MVC.controller.simulation_controller import build_controller


def main() -> None:
    output_directory = Path(__file__).resolve().parent / "outputs"
    build_controller(output_directory).run()


if __name__ == "__main__":
    main()
