from typing import Literal

InboxCallerReason = Literal["carrier_dropped", "rang_out"]

INBOX_CALLER_REASON_VALUES: set[InboxCallerReason] = {
    "carrier_dropped",
    "rang_out",
}


def check_inbox_caller_reason(value: str) -> InboxCallerReason:
    if value in INBOX_CALLER_REASON_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_CALLER_REASON_VALUES!r}"
    )
