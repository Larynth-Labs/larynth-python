from typing import Literal

CallHandlingInterruptions = Literal["easy", "hard", "normal", "off"]

CALL_HANDLING_INTERRUPTIONS_VALUES: set[CallHandlingInterruptions] = {
    "easy",
    "hard",
    "normal",
    "off",
}


def check_call_handling_interruptions(value: str) -> CallHandlingInterruptions:
    if value in CALL_HANDLING_INTERRUPTIONS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_HANDLING_INTERRUPTIONS_VALUES!r}"
    )
