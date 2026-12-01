from typing import Literal

ListInboxItemsNewestState = Literal["done", "open", "snoozed"]

LIST_INBOX_ITEMS_NEWEST_STATE_VALUES: set[ListInboxItemsNewestState] = {
    "done",
    "open",
    "snoozed",
}


def check_list_inbox_items_newest_state(value: str) -> ListInboxItemsNewestState:
    if value in LIST_INBOX_ITEMS_NEWEST_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INBOX_ITEMS_NEWEST_STATE_VALUES!r}"
    )
