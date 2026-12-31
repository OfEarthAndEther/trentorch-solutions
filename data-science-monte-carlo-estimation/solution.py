import numpy as np
from collections.abc import Callable
from typing import Any


def monte_carlo_mean(f: Callable[..., Any], sampler: Any, n: int, rng: np.random.Generator) -> tuple:
    """
    f: vectorized function, takes an array of draws and returns an array
    sampler: sampler(rng, n) returns a 1D array of n independent draws
    n: number of draws (n >= 2)

    Calls sampler exactly once. Returns (estimate, standard_error) as
    floats: the mean of f(samples) and its sample standard deviation
    (ddof=1) divided by sqrt(n).
    """
    values = np.asarray(f(sampler(rng, n)), dtype=float)
    return float(values.mean()), float(values.std(ddof=1) / math.sqrt(n))


def estimate_pi(n: int, rng: np.random.Generator) -> float:
    """
    Draws x = rng.random(n) and then y = rng.random(n), counts the points
    with x**2 + y**2 <= 1 and returns 4 * count / n as a float.
    """
    x = rng.random(n)
    y = rng.random(n)
    inside = int(np.sum(x**2 + y**2 <= 1.0))
    return float(4.0*inside / n)


def monte_carlo_integral(f: Callable[..., Any], a: float, b: float, n: int, rng: np.random.Generator) -> float:
    """
    Draws u = rng.uniform(a, b, size=n) once and returns
    (b - a) * mean(f(u)) as a float. f is vectorized.
    """
    u = rng.uniform(a, b, size=n)
    return float((b-a)*np.mean(f(u)))


def samples_for_precision(std: float, target_se: float) -> int:
    """
    Returns the smallest integer n with std / sqrt(n) <= target_se.

    Raises:
        ValueError: if target_se <= 0.
    """
    if target_se <= 0:
        raise ValueError("target_se must be positive")
    return int(math.ceil((std/target_se)**2))
