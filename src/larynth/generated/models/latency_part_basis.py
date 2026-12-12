from typing import Literal

LatencyPartBasis = Literal["lab", "listed", "live"]

LATENCY_PART_BASIS_VALUES: set[LatencyPartBasis] = {
    "lab",
    "listed",
    "live",
}


def check_latency_part_basis(value: str) -> LatencyPartBasis:
    if value in LATENCY_PART_BASIS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LATENCY_PART_BASIS_VALUES!r}"
    )
