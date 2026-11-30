from typing import Literal

InboxParamsRequestKind = Literal["campaign_launch", "number_purchase"]

INBOX_PARAMS_REQUEST_KIND_VALUES: set[InboxParamsRequestKind] = {
    "campaign_launch",
    "number_purchase",
}


def check_inbox_params_request_kind(value: str) -> InboxParamsRequestKind:
    if value in INBOX_PARAMS_REQUEST_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_PARAMS_REQUEST_KIND_VALUES!r}"
    )
