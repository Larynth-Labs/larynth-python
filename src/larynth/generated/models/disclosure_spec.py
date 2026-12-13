from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.disclosure_spec_inbound_ai import (
    DisclosureSpecInboundAi,
    check_disclosure_spec_inbound_ai,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DisclosureSpec")


@_attrs_define
class DisclosureSpec:
    """
    Attributes:
        inbound_ai (DisclosureSpecInboundAi | Unset): Deprecated and ignored: every call opens with the opening line
        opening_line (str | Unset): The first sentence of every call, inbound and outbound, spoken in the agent's voice
            right before the greeting. Trimmed; empty uses opening_line_default
        opening_line_default (str | Unset): The default opening line for this version's language on an inbound call,
            following its recording setting; ignored on input
    """

    inbound_ai: DisclosureSpecInboundAi | Unset = UNSET
    opening_line: str | Unset = UNSET
    opening_line_default: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        inbound_ai: str | Unset = UNSET
        if not isinstance(self.inbound_ai, Unset):
            inbound_ai = self.inbound_ai

        opening_line = self.opening_line

        opening_line_default = self.opening_line_default

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inbound_ai is not UNSET:
            field_dict["inbound_ai"] = inbound_ai
        if opening_line is not UNSET:
            field_dict["opening_line"] = opening_line
        if opening_line_default is not UNSET:
            field_dict["opening_line_default"] = opening_line_default

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _inbound_ai = d.pop("inbound_ai", UNSET)
        inbound_ai: DisclosureSpecInboundAi | Unset
        if isinstance(_inbound_ai, Unset):
            inbound_ai = UNSET
        else:
            inbound_ai = check_disclosure_spec_inbound_ai(_inbound_ai)

        opening_line = d.pop("opening_line", UNSET)

        opening_line_default = d.pop("opening_line_default", UNSET)

        disclosure_spec = cls(
            inbound_ai=inbound_ai,
            opening_line=opening_line,
            opening_line_default=opening_line_default,
        )

        return disclosure_spec
