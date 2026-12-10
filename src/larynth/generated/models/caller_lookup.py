from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CallerLookup")


@_attrs_define
class CallerLookup:
    """
    Attributes:
        active (bool): False while the endpoint is disabled; calls then start without lookup variables
        enabled (bool): False when the agent has no lookup
        endpoint_id (UUID | Unset): Webhook endpoint that receives call.lookup requests
        timeout_ms (int | Unset): Longest wait for the answer; on timeout the call starts without lookup variables
        updated_at (datetime.datetime | Unset):
        url (str | Unset): The endpoint's URL
    """

    active: bool
    enabled: bool
    endpoint_id: UUID | Unset = UNSET
    timeout_ms: int | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        enabled = self.enabled

        endpoint_id: str | Unset = UNSET
        if not isinstance(self.endpoint_id, Unset):
            endpoint_id = str(self.endpoint_id)

        timeout_ms = self.timeout_ms

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "enabled": enabled,
            }
        )
        if endpoint_id is not UNSET:
            field_dict["endpoint_id"] = endpoint_id
        if timeout_ms is not UNSET:
            field_dict["timeout_ms"] = timeout_ms
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        active = d.pop("active")

        enabled = d.pop("enabled")

        _endpoint_id = d.pop("endpoint_id", UNSET)
        endpoint_id: UUID | Unset
        if isinstance(_endpoint_id, Unset):
            endpoint_id = UNSET
        else:
            endpoint_id = UUID(_endpoint_id)

        timeout_ms = d.pop("timeout_ms", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        url = d.pop("url", UNSET)

        caller_lookup = cls(
            active=active,
            enabled=enabled,
            endpoint_id=endpoint_id,
            timeout_ms=timeout_ms,
            updated_at=updated_at,
            url=url,
        )

        return caller_lookup
