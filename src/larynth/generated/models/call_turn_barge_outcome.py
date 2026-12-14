from typing import Literal

CallTurnBargeOutcome = Literal["resumed", "taken"]

CALL_TURN_BARGE_OUTCOME_VALUES: set[CallTurnBargeOutcome] = {
    "resumed",
    "taken",
}


def check_call_turn_barge_outcome(value: str) -> CallTurnBargeOutcome:
    if value in CALL_TURN_BARGE_OUTCOME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_TURN_BARGE_OUTCOME_VALUES!r}"
    )
