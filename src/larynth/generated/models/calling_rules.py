from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.frequency_cap_rule import FrequencyCapRule
    from ..models.informational_calling_rules import InformationalCallingRules
    from ..models.telemarketing_calling_rules import TelemarketingCallingRules


T = TypeVar("T", bound="CallingRules")


@_attrs_define
class CallingRules:
    """
    Attributes:
        frequency_cap (FrequencyCapRule):
        informational (InformationalCallingRules):
        telemarketing (TelemarketingCallingRules):
    """

    frequency_cap: FrequencyCapRule
    informational: InformationalCallingRules
    telemarketing: TelemarketingCallingRules

    def to_dict(self) -> dict[str, Any]:
        frequency_cap = self.frequency_cap.to_dict()

        informational = self.informational.to_dict()

        telemarketing = self.telemarketing.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "frequency_cap": frequency_cap,
                "informational": informational,
                "telemarketing": telemarketing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.frequency_cap_rule import FrequencyCapRule
        from ..models.informational_calling_rules import InformationalCallingRules
        from ..models.telemarketing_calling_rules import TelemarketingCallingRules

        d = dict(src_dict)
        frequency_cap = FrequencyCapRule.from_dict(d.pop("frequency_cap"))

        informational = InformationalCallingRules.from_dict(d.pop("informational"))

        telemarketing = TelemarketingCallingRules.from_dict(d.pop("telemarketing"))

        calling_rules = cls(
            frequency_cap=frequency_cap,
            informational=informational,
            telemarketing=telemarketing,
        )

        return calling_rules
