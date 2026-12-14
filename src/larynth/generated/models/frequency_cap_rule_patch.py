from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FrequencyCapRulePatch")


@_attrs_define
class FrequencyCapRulePatch:
    """
    Attributes:
        per_24h (int | None | Unset):
    """

    per_24h: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        per_24h: int | None | Unset
        if isinstance(self.per_24h, Unset):
            per_24h = UNSET
        else:
            per_24h = self.per_24h

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if per_24h is not UNSET:
            field_dict["per_24h"] = per_24h

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_per_24h(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        per_24h = _parse_per_24h(d.pop("per_24h", UNSET))

        frequency_cap_rule_patch = cls(
            per_24h=per_24h,
        )

        return frequency_cap_rule_patch
