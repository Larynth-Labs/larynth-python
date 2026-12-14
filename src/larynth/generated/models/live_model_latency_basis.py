from typing import Literal

LiveModelLatencyBasis = Literal["lab", "listed", "live"]

LIVE_MODEL_LATENCY_BASIS_VALUES: set[LiveModelLatencyBasis] = {
    "lab",
    "listed",
    "live",
}


def check_live_model_latency_basis(value: str) -> LiveModelLatencyBasis:
    if value in LIVE_MODEL_LATENCY_BASIS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIVE_MODEL_LATENCY_BASIS_VALUES!r}"
    )
