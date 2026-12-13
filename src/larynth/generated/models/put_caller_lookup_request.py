from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PutCallerLookupRequest")


@_attrs_define
class PutCallerLookupRequest:
    """
    Attributes:
        endpoint_id (UUID): A webhook endpoint of this workspace subscribed to call.lookup
        timeout_ms (int | Unset): Milliseconds to wait for the answer Default: 300.
    """

    endpoint_id: UUID
    timeout_ms: int | Unset = 300

    def to_dict(self) -> dict[str, Any]:
        endpoint_id = str(self.endpoint_id)

        timeout_ms = self.timeout_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "endpoint_id": endpoint_id,
            }
        )
        if timeout_ms is not UNSET:
            field_dict["timeout_ms"] = timeout_ms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        endpoint_id = UUID(d.pop("endpoint_id"))

        timeout_ms = d.pop("timeout_ms", UNSET)

        put_caller_lookup_request = cls(
            endpoint_id=endpoint_id,
            timeout_ms=timeout_ms,
        )

        return put_caller_lookup_request
