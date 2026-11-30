from typing import Literal

WorkspaceSummaryStatus = Literal["active", "suspended"]

WORKSPACE_SUMMARY_STATUS_VALUES: set[WorkspaceSummaryStatus] = {
    "active",
    "suspended",
}


def check_workspace_summary_status(value: str) -> WorkspaceSummaryStatus:
    if value in WORKSPACE_SUMMARY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WORKSPACE_SUMMARY_STATUS_VALUES!r}"
    )
