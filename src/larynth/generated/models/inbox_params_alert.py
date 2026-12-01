from typing import Literal

InboxParamsAlert = Literal["missed_calls_spike", "tool_failing", "transfers_failing"]

INBOX_PARAMS_ALERT_VALUES: set[InboxParamsAlert] = {
    "missed_calls_spike",
    "tool_failing",
    "transfers_failing",
}


def check_inbox_params_alert(value: str) -> InboxParamsAlert:
    if value in INBOX_PARAMS_ALERT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_PARAMS_ALERT_VALUES!r}"
    )
