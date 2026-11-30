from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.workspace_summary_region import (
    WorkspaceSummaryRegion,
    check_workspace_summary_region,
)
from ..models.workspace_summary_role import (
    WorkspaceSummaryRole,
    check_workspace_summary_role,
)
from ..models.workspace_summary_status import (
    WorkspaceSummaryStatus,
    check_workspace_summary_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceSummary")


@_attrs_define
class WorkspaceSummary:
    """
    Attributes:
        api_base (str): API base URL of the workspace's home region
        id (UUID):
        name (str):
        region (WorkspaceSummaryRegion):
        require_mfa (bool):
        role (WorkspaceSummaryRole):
        status (WorkspaceSummaryStatus):
        last_used_at (datetime.datetime | Unset):
        mcp_url (str | Unset): Hosted MCP server of the workspace's home region
    """

    api_base: str
    id: UUID
    name: str
    region: WorkspaceSummaryRegion
    require_mfa: bool
    role: WorkspaceSummaryRole
    status: WorkspaceSummaryStatus
    last_used_at: datetime.datetime | Unset = UNSET
    mcp_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        api_base = self.api_base

        id = str(self.id)

        name = self.name

        region: str = self.region

        require_mfa = self.require_mfa

        role: str = self.role

        status: str = self.status

        last_used_at: str | Unset = UNSET
        if not isinstance(self.last_used_at, Unset):
            last_used_at = self.last_used_at.isoformat()

        mcp_url = self.mcp_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_base": api_base,
                "id": id,
                "name": name,
                "region": region,
                "require_mfa": require_mfa,
                "role": role,
                "status": status,
            }
        )
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if mcp_url is not UNSET:
            field_dict["mcp_url"] = mcp_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        api_base = d.pop("api_base")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        region = check_workspace_summary_region(d.pop("region"))

        require_mfa = d.pop("require_mfa")

        role = check_workspace_summary_role(d.pop("role"))

        status = check_workspace_summary_status(d.pop("status"))

        _last_used_at = d.pop("last_used_at", UNSET)
        last_used_at: datetime.datetime | Unset
        if isinstance(_last_used_at, Unset):
            last_used_at = UNSET
        else:
            last_used_at = datetime.datetime.fromisoformat(_last_used_at)

        mcp_url = d.pop("mcp_url", UNSET)

        workspace_summary = cls(
            api_base=api_base,
            id=id,
            name=name,
            region=region,
            require_mfa=require_mfa,
            role=role,
            status=status,
            last_used_at=last_used_at,
            mcp_url=mcp_url,
        )

        return workspace_summary
