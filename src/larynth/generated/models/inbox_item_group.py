from typing import Literal

InboxItemGroup = Literal["customers", "running"]

INBOX_ITEM_GROUP_VALUES: set[InboxItemGroup] = {
    "customers",
    "running",
}


def check_inbox_item_group(value: str) -> InboxItemGroup:
    if value in INBOX_ITEM_GROUP_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ITEM_GROUP_VALUES!r}"
    )
