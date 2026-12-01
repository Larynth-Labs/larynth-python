from typing import Literal

WorkspaceSummaryRegion = Literal["apac", "eu", "us"]

WORKSPACE_SUMMARY_REGION_VALUES: set[WorkspaceSummaryRegion] = {
    "apac",
    "eu",
    "us",
}


def check_workspace_summary_region(value: str) -> WorkspaceSummaryRegion:
    if value in WORKSPACE_SUMMARY_REGION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WORKSPACE_SUMMARY_REGION_VALUES!r}"
    )
