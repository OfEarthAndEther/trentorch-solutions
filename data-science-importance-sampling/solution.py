
import numpy as np
from collections.abc import Callable
from typing import Any


def importance_estimate(
    f: Callable[..., Any],
    p_pdf: Callable[..., Any],
    q_pdf: Callable[..., Any],
    draws: np.ndarray
) -> float:

    weights = p_pdf(draws) / q_pdf(draws)

    return float(np.mean(f(draws) * weights))


def self_normalized_estimate(
    f: Callable[..., Any],
    p_pdf: Callable[..., Any],
    q_pdf: Callable[..., Any],
    draws: np.ndarray
) -> float:

    weights = p_pdf(draws) / q_pdf(draws)

    return float(
        np.sum(f(draws) * weights) / np.sum(weights)
    )


def effective_sample_size(weights: np.ndarray) -> float:

    return float(
        np.sum(weights) ** 2 / np.sum(weights ** 2)
    )
