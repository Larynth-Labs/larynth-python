from typing import Literal

InboxItemKind = Literal[
    "balance_runway",
    "booking_changed",
    "booking_confirm",
    "callback",
    "campaign_paused",
    "customer_alert",
    "dropped_callers",
    "integration_disconnected",
    "message",
    "spending_request",
    "teach",
    "tool_changed",
    "tool_disconnected",
]

INBOX_ITEM_KIND_VALUES: set[InboxItemKind] = {
    "balance_runway",
    "booking_changed",
    "booking_confirm",
    "callback",
    "campaign_paused",
    "customer_alert",
    "dropped_callers",
    "integration_disconnected",
    "message",
    "spending_request",
    "teach",
    "tool_changed",
    "tool_disconnected",
}


def check_inbox_item_kind(value: str) -> InboxItemKind:
    if value in INBOX_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ITEM_KIND_VALUES!r}"
    )
