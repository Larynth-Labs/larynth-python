from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.inbox_caller_reason import InboxCallerReason, check_inbox_caller_reason
from ..types import UNSET, Unset

T = TypeVar("T", bound="InboxCaller")


@_attrs_define
class InboxCaller:
    """
    Attributes:
        at (datetime.datetime):
        e164 (str):
        reason (InboxCallerReason):
        name (str | Unset):
    """

    at: datetime.datetime
    e164: str
    reason: InboxCallerReason
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        e164 = self.e164

        reason: str = self.reason

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "e164": e164,
                "reason": reason,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        e164 = d.pop("e164")

        reason = check_inbox_caller_reason(d.pop("reason"))

        name = d.pop("name", UNSET)

        inbox_caller = cls(
            at=at,
            e164=e164,
            reason=reason,
            name=name,
        )

        return inbox_caller
