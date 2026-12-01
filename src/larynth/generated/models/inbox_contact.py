from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="InboxContact")


@_attrs_define
class InboxContact:
    """
    Attributes:
        e164 (str | Unset):
        name (str | Unset):
    """

    e164: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        e164 = self.e164

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if e164 is not UNSET:
            field_dict["e164"] = e164
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        e164 = d.pop("e164", UNSET)

        name = d.pop("name", UNSET)

        inbox_contact = cls(
            e164=e164,
            name=name,
        )

        return inbox_contact
