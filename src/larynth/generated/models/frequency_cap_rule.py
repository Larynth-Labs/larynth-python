from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FrequencyCapRule")


@_attrs_define
class FrequencyCapRule:
    """
    Attributes:
        per_24h (int): Calls per person per rolling 24 hours
    """

    per_24h: int

    def to_dict(self) -> dict[str, Any]:
        per_24h = self.per_24h

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "per_24h": per_24h,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        per_24h = d.pop("per_24h")

        frequency_cap_rule = cls(
            per_24h=per_24h,
        )

        return frequency_cap_rule
