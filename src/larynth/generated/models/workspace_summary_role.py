from typing import Literal

WorkspaceSummaryRole = Literal["admin", "member", "owner", "viewer"]

WORKSPACE_SUMMARY_ROLE_VALUES: set[WorkspaceSummaryRole] = {
    "admin",
    "member",
    "owner",
    "viewer",
}


def check_workspace_summary_role(value: str) -> WorkspaceSummaryRole:
    if value in WORKSPACE_SUMMARY_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WORKSPACE_SUMMARY_ROLE_VALUES!r}"
    )
