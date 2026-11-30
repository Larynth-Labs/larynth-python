from typing import Literal

InboxActionReason = Literal["outbound_locked", "role"]

INBOX_ACTION_REASON_VALUES: set[InboxActionReason] = {
    "outbound_locked",
    "role",
}


def check_inbox_action_reason(value: str) -> InboxActionReason:
    if value in INBOX_ACTION_REASON_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ACTION_REASON_VALUES!r}"
    )
