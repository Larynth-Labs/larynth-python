from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """
    Attributes:
        created_at (datetime.datetime):
        email (str):
        id (UUID):
        mfa_enabled (bool):
        last_login_at (datetime.datetime | Unset):
        locale (str | Unset):
        name (str | Unset):
    """

    created_at: datetime.datetime
    email: str
    id: UUID
    mfa_enabled: bool
    last_login_at: datetime.datetime | Unset = UNSET
    locale: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        email = self.email

        id = str(self.id)

        mfa_enabled = self.mfa_enabled

        last_login_at: str | Unset = UNSET
        if not isinstance(self.last_login_at, Unset):
            last_login_at = self.last_login_at.isoformat()

        locale = self.locale

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "email": email,
                "id": id,
                "mfa_enabled": mfa_enabled,
            }
        )
        if last_login_at is not UNSET:
            field_dict["last_login_at"] = last_login_at
        if locale is not UNSET:
            field_dict["locale"] = locale
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        email = d.pop("email")

        id = UUID(d.pop("id"))

        mfa_enabled = d.pop("mfa_enabled")

        _last_login_at = d.pop("last_login_at", UNSET)
        last_login_at: datetime.datetime | Unset
        if isinstance(_last_login_at, Unset):
            last_login_at = UNSET
        else:
            last_login_at = datetime.datetime.fromisoformat(_last_login_at)

        locale = d.pop("locale", UNSET)

        name = d.pop("name", UNSET)

        user = cls(
            created_at=created_at,
            email=email,
            id=id,
            mfa_enabled=mfa_enabled,
            last_login_at=last_login_at,
            locale=locale,
            name=name,
        )

        return user
