from typing import Literal

InboxItemTone = Literal["accent", "neutral", "stop", "warn"]

INBOX_ITEM_TONE_VALUES: set[InboxItemTone] = {
    "accent",
    "neutral",
    "stop",
    "warn",
}


def check_inbox_item_tone(value: str) -> InboxItemTone:
    if value in INBOX_ITEM_TONE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ITEM_TONE_VALUES!r}"
    )
