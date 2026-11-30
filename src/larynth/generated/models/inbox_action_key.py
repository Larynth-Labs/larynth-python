from typing import Literal

InboxActionKey = Literal[
    "approve",
    "call_back_agent",
    "call_back_phone",
    "confirm",
    "decline",
    "done",
    "forward",
    "open_agent",
    "open_call",
    "open_tool",
    "reconnect",
    "reject",
    "resume_campaign",
    "review_campaign",
    "review_tool",
    "see_calls",
    "snooze",
    "teach",
    "top_up",
]

INBOX_ACTION_KEY_VALUES: set[InboxActionKey] = {
    "approve",
    "call_back_agent",
    "call_back_phone",
    "confirm",
    "decline",
    "done",
    "forward",
    "open_agent",
    "open_call",
    "open_tool",
    "reconnect",
    "reject",
    "resume_campaign",
    "review_campaign",
    "review_tool",
    "see_calls",
    "snooze",
    "teach",
    "top_up",
}


def check_inbox_action_key(value: str) -> InboxActionKey:
    if value in INBOX_ACTION_KEY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_ACTION_KEY_VALUES!r}"
    )
