from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="InformationalCallingRulesPatch")


@_attrs_define
class InformationalCallingRulesPatch:
    """
    Attributes:
        ca_preamble (bool | None | Unset):
        calling_hours (bool | None | Unset):
        consent_record (bool | None | Unset):
        dnc_registries (bool | None | Unset):
        frequency_caps (bool | None | Unset):
        machine_message (bool | None | Unset):
        sms_consent (bool | None | Unset):
    """

    ca_preamble: bool | None | Unset = UNSET
    calling_hours: bool | None | Unset = UNSET
    consent_record: bool | None | Unset = UNSET
    dnc_registries: bool | None | Unset = UNSET
    frequency_caps: bool | None | Unset = UNSET
    machine_message: bool | None | Unset = UNSET
    sms_consent: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ca_preamble: bool | None | Unset
        if isinstance(self.ca_preamble, Unset):
            ca_preamble = UNSET
        else:
            ca_preamble = self.ca_preamble

        calling_hours: bool | None | Unset
        if isinstance(self.calling_hours, Unset):
            calling_hours = UNSET
        else:
            calling_hours = self.calling_hours

        consent_record: bool | None | Unset
        if isinstance(self.consent_record, Unset):
            consent_record = UNSET
        else:
            consent_record = self.consent_record

        dnc_registries: bool | None | Unset
        if isinstance(self.dnc_registries, Unset):
            dnc_registries = UNSET
        else:
            dnc_registries = self.dnc_registries

        frequency_caps: bool | None | Unset
        if isinstance(self.frequency_caps, Unset):
            frequency_caps = UNSET
        else:
            frequency_caps = self.frequency_caps

        machine_message: bool | None | Unset
        if isinstance(self.machine_message, Unset):
            machine_message = UNSET
        else:
            machine_message = self.machine_message

        sms_consent: bool | None | Unset
        if isinstance(self.sms_consent, Unset):
            sms_consent = UNSET
        else:
            sms_consent = self.sms_consent

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ca_preamble is not UNSET:
            field_dict["ca_preamble"] = ca_preamble
        if calling_hours is not UNSET:
            field_dict["calling_hours"] = calling_hours
        if consent_record is not UNSET:
            field_dict["consent_record"] = consent_record
        if dnc_registries is not UNSET:
            field_dict["dnc_registries"] = dnc_registries
        if frequency_caps is not UNSET:
            field_dict["frequency_caps"] = frequency_caps
        if machine_message is not UNSET:
            field_dict["machine_message"] = machine_message
        if sms_consent is not UNSET:
            field_dict["sms_consent"] = sms_consent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_ca_preamble(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ca_preamble = _parse_ca_preamble(d.pop("ca_preamble", UNSET))

        def _parse_calling_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        calling_hours = _parse_calling_hours(d.pop("calling_hours", UNSET))

        def _parse_consent_record(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        consent_record = _parse_consent_record(d.pop("consent_record", UNSET))

        def _parse_dnc_registries(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dnc_registries = _parse_dnc_registries(d.pop("dnc_registries", UNSET))

        def _parse_frequency_caps(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        frequency_caps = _parse_frequency_caps(d.pop("frequency_caps", UNSET))

        def _parse_machine_message(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        machine_message = _parse_machine_message(d.pop("machine_message", UNSET))

        def _parse_sms_consent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sms_consent = _parse_sms_consent(d.pop("sms_consent", UNSET))

        informational_calling_rules_patch = cls(
            ca_preamble=ca_preamble,
            calling_hours=calling_hours,
            consent_record=consent_record,
            dnc_registries=dnc_registries,
            frequency_caps=frequency_caps,
            machine_message=machine_message,
            sms_consent=sms_consent,
        )

        return informational_calling_rules_patch
