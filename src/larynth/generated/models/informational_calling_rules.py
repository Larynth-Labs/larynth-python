from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="InformationalCallingRules")


@_attrs_define
class InformationalCallingRules:
    """
    Attributes:
        ca_preamble (bool):
        calling_hours (bool):
        consent_record (bool):
        dnc_registries (bool):
        frequency_caps (bool):
        machine_message (bool):
        sms_consent (bool):
    """

    ca_preamble: bool
    calling_hours: bool
    consent_record: bool
    dnc_registries: bool
    frequency_caps: bool
    machine_message: bool
    sms_consent: bool

    def to_dict(self) -> dict[str, Any]:
        ca_preamble = self.ca_preamble

        calling_hours = self.calling_hours

        consent_record = self.consent_record

        dnc_registries = self.dnc_registries

        frequency_caps = self.frequency_caps

        machine_message = self.machine_message

        sms_consent = self.sms_consent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ca_preamble": ca_preamble,
                "calling_hours": calling_hours,
                "consent_record": consent_record,
                "dnc_registries": dnc_registries,
                "frequency_caps": frequency_caps,
                "machine_message": machine_message,
                "sms_consent": sms_consent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        ca_preamble = d.pop("ca_preamble")

        calling_hours = d.pop("calling_hours")

        consent_record = d.pop("consent_record")

        dnc_registries = d.pop("dnc_registries")

        frequency_caps = d.pop("frequency_caps")

        machine_message = d.pop("machine_message")

        sms_consent = d.pop("sms_consent")

        informational_calling_rules = cls(
            ca_preamble=ca_preamble,
            calling_hours=calling_hours,
            consent_record=consent_record,
            dnc_registries=dnc_registries,
            frequency_caps=frequency_caps,
            machine_message=machine_message,
            sms_consent=sms_consent,
        )

        return informational_calling_rules
