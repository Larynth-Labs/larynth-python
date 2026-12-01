from typing import Literal

InboxItemState = Literal["done", "open", "snoozed"]

INBOX_ITEM_STATE_VALUES: set[InboxItemState] = {
    "done",
    "open",
    "snoozed",
}


def check_inbox_item_state(value: str) -> InboxItemState:
    if value in INBOX_ITEM_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ITEM_STATE_VALUES!r}"
    )
