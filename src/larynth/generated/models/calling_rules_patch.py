from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.frequency_cap_rule_patch import FrequencyCapRulePatch
    from ..models.informational_calling_rules_patch import (
        InformationalCallingRulesPatch,
    )
    from ..models.telemarketing_calling_rules_patch import (
        TelemarketingCallingRulesPatch,
    )


T = TypeVar("T", bound="CallingRulesPatch")


@_attrs_define
class CallingRulesPatch:
    """
    Attributes:
        frequency_cap (FrequencyCapRulePatch | Unset):
        informational (InformationalCallingRulesPatch | Unset):
        telemarketing (TelemarketingCallingRulesPatch | Unset):
    """

    frequency_cap: FrequencyCapRulePatch | Unset = UNSET
    informational: InformationalCallingRulesPatch | Unset = UNSET
    telemarketing: TelemarketingCallingRulesPatch | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        frequency_cap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.frequency_cap, Unset):
            frequency_cap = self.frequency_cap.to_dict()

        informational: dict[str, Any] | Unset = UNSET
        if not isinstance(self.informational, Unset):
            informational = self.informational.to_dict()

        telemarketing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.telemarketing, Unset):
            telemarketing = self.telemarketing.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if frequency_cap is not UNSET:
            field_dict["frequency_cap"] = frequency_cap
        if informational is not UNSET:
            field_dict["informational"] = informational
        if telemarketing is not UNSET:
            field_dict["telemarketing"] = telemarketing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.frequency_cap_rule_patch import FrequencyCapRulePatch
        from ..models.informational_calling_rules_patch import (
            InformationalCallingRulesPatch,
        )
        from ..models.telemarketing_calling_rules_patch import (
            TelemarketingCallingRulesPatch,
        )

        d = dict(src_dict)
        _frequency_cap = d.pop("frequency_cap", UNSET)
        frequency_cap: FrequencyCapRulePatch | Unset
        if isinstance(_frequency_cap, Unset):
            frequency_cap = UNSET
        else:
            frequency_cap = FrequencyCapRulePatch.from_dict(_frequency_cap)

        _informational = d.pop("informational", UNSET)
        informational: InformationalCallingRulesPatch | Unset
        if isinstance(_informational, Unset):
            informational = UNSET
        else:
            informational = InformationalCallingRulesPatch.from_dict(_informational)

        _telemarketing = d.pop("telemarketing", UNSET)
        telemarketing: TelemarketingCallingRulesPatch | Unset
        if isinstance(_telemarketing, Unset):
            telemarketing = UNSET
        else:
            telemarketing = TelemarketingCallingRulesPatch.from_dict(_telemarketing)

        calling_rules_patch = cls(
            frequency_cap=frequency_cap,
            informational=informational,
            telemarketing=telemarketing,
        )

        return calling_rules_patch
