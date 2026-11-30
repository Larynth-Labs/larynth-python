from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.upsert_contact_by_phone_request_custom_fields import (
        UpsertContactByPhoneRequestCustomFields,
    )


T = TypeVar("T", bound="UpsertContactByPhoneRequest")


@_attrs_define
class UpsertContactByPhoneRequest:
    """
    Attributes:
        company (str | Unset):
        custom_fields (UpsertContactByPhoneRequestCustomFields | Unset): Merged into the existing custom fields; a null
            value removes the key. At most 40 fields per contact, 500 characters each
        email (str | Unset):
        first_name (str | Unset):
        last_name (str | Unset):
        notes (str | Unset):
        tags (list[str] | Unset): Replaces the tags when present
    """

    company: str | Unset = UNSET
    custom_fields: UpsertContactByPhoneRequestCustomFields | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    notes: str | Unset = UNSET
    tags: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        notes = self.notes

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if company is not UNSET:
            field_dict["company"] = company
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if notes is not UNSET:
            field_dict["notes"] = notes
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.upsert_contact_by_phone_request_custom_fields import (
            UpsertContactByPhoneRequestCustomFields,
        )

        d = dict(src_dict)
        company = d.pop("company", UNSET)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: UpsertContactByPhoneRequestCustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = UpsertContactByPhoneRequestCustomFields.from_dict(
                _custom_fields
            )

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        notes = d.pop("notes", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        upsert_contact_by_phone_request = cls(
            company=company,
            custom_fields=custom_fields,
            email=email,
            first_name=first_name,
            last_name=last_name,
            notes=notes,
            tags=tags,
        )

        return upsert_contact_by_phone_request
