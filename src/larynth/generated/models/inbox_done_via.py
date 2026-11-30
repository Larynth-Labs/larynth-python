from typing import Literal

InboxDoneVia = Literal["auto", "manual"]

INBOX_DONE_VIA_VALUES: set[InboxDoneVia] = {
    "auto",
    "manual",
}


def check_inbox_done_via(value: str) -> InboxDoneVia:
    if value in INBOX_DONE_VIA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_DONE_VIA_VALUES!r}"
    )
