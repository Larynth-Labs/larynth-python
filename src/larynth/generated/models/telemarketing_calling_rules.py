from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TelemarketingCallingRules")


@_attrs_define
class TelemarketingCallingRules:
    """
    Attributes:
        ca_preamble (bool): California preamble on calls to California numbers
        calling_hours (bool): 8:00-21:00 callee local time, state windows, Sunday and holiday rules; an unknown time
            zone is not dialed
        consent_record (bool): A stored consent record is required before dialing
        dnc_registries (bool): National and state do-not-call registry screening; the internal do-not-call list always
            applies
        frequency_caps (bool): Per-person caps: frequency_cap.per_24h and state caps
        machine_message (bool): Business and callback message left when a machine answers
        sales_optout_line (bool): Opt-out instruction after the opening line and the toll-free opt-out line in voicemail
        sms_consent (bool): Same-call SMS consent and hold on an unclear reply
    """

    ca_preamble: bool
    calling_hours: bool
    consent_record: bool
    dnc_registries: bool
    frequency_caps: bool
    machine_message: bool
    sales_optout_line: bool
    sms_consent: bool

    def to_dict(self) -> dict[str, Any]:
        ca_preamble = self.ca_preamble

        calling_hours = self.calling_hours

        consent_record = self.consent_record

        dnc_registries = self.dnc_registries

        frequency_caps = self.frequency_caps

        machine_message = self.machine_message

        sales_optout_line = self.sales_optout_line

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
                "sales_optout_line": sales_optout_line,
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

        sales_optout_line = d.pop("sales_optout_line")

        sms_consent = d.pop("sms_consent")

        telemarketing_calling_rules = cls(
            ca_preamble=ca_preamble,
            calling_hours=calling_hours,
            consent_record=consent_record,
            dnc_registries=dnc_registries,
            frequency_caps=frequency_caps,
            machine_message=machine_message,
            sales_optout_line=sales_optout_line,
            sms_consent=sms_consent,
        )

        return telemarketing_calling_rules
