from typing import Literal

CallTurnFiller = Literal["dead_air", "tool", "ttft"]

CALL_TURN_FILLER_VALUES: set[CallTurnFiller] = {
    "dead_air",
    "tool",
    "ttft",
}


def check_call_turn_filler(value: str) -> CallTurnFiller:
    if value in CALL_TURN_FILLER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_TURN_FILLER_VALUES!r}"
    )
