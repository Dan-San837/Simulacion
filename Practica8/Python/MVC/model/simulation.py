"""Generation and statistical analysis for inverse-transform sampling."""

from dataclasses import dataclass
import math
import random


@dataclass(frozen=True)
class SimulationConfig:
    sample_size: int = 10_000
    lambdas: tuple[float, ...] = (0.5, 1.0, 2.0)
    seed: int = 42

    def __post_init__(self) -> None:
        if self.sample_size <= 0:
            raise ValueError("El tamaño de muestra debe ser mayor que cero.")
        if not self.lambdas or any(rate <= 0 for rate in self.lambdas):
            raise ValueError("Todas las tasas lambda deben ser mayores que cero.")


@dataclass(frozen=True)
class Statistics:
    mean: float
    variance: float


@dataclass(frozen=True)
class SimulationResult:
    uniforms: tuple[float, ...]
    exponential_samples: dict[float, tuple[float, ...]]
    uniform_statistics: Statistics
    exponential_statistics: dict[float, Statistics]


class SimulationService:
    

    def __init__(self, config: SimulationConfig) -> None:
        self._config = config
        self._random = random.Random(config.seed)

    def run(self) -> SimulationResult:
        uniforms = tuple(
            self._random.random() for _ in range(self._config.sample_size)
        )
        samples_by_lambda = {
            rate: tuple(-math.log1p(-value) / rate for value in uniforms)
            for rate in self._config.lambdas
        }
        return SimulationResult(
            uniforms=uniforms,
            exponential_samples=samples_by_lambda,
            uniform_statistics=self._statistics(uniforms),
            exponential_statistics={
                rate: self._statistics(samples)
                for rate, samples in samples_by_lambda.items()
            },
        )

    @staticmethod
    def _statistics(values: tuple[float, ...]) -> Statistics:
        mean = math.fsum(values) / len(values)
        variance = math.fsum((value - mean) ** 2 for value in values) / len(values)
        return Statistics(mean=mean, variance=variance)
