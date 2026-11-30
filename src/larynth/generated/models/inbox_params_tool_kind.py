from typing import Literal

InboxParamsToolKind = Literal["mcp", "workspace_http"]

INBOX_PARAMS_TOOL_KIND_VALUES: set[InboxParamsToolKind] = {
    "mcp",
    "workspace_http",
}


def check_inbox_params_tool_kind(value: str) -> InboxParamsToolKind:
    if value in INBOX_PARAMS_TOOL_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INBOX_PARAMS_TOOL_KIND_VALUES!r}"
    )
