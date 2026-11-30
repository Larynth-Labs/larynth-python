from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.contact import Contact


T = TypeVar("T", bound="UpsertContactByPhoneResult")


@_attrs_define
class UpsertContactByPhoneResult:
    """
    Attributes:
        contact (Contact):
        created (bool):
    """

    contact: Contact
    created: bool

    def to_dict(self) -> dict[str, Any]:
        contact = self.contact.to_dict()

        created = self.created

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "contact": contact,
                "created": created,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contact import Contact

        d = dict(src_dict)
        contact = Contact.from_dict(d.pop("contact"))

        created = d.pop("created")

        upsert_contact_by_phone_result = cls(
            contact=contact,
            created=created,
        )

        return upsert_contact_by_phone_result
