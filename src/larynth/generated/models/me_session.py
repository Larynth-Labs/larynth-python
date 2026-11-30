from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MeSession")


@_attrs_define
class MeSession:
    """
    Attributes:
        authenticated_at (datetime.datetime):
        id (UUID):
        mfa_satisfied (bool):
        reauth_until (datetime.datetime | Unset): Until when re-authenticated operations need no new check
    """

    authenticated_at: datetime.datetime
    id: UUID
    mfa_satisfied: bool
    reauth_until: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        authenticated_at = self.authenticated_at.isoformat()

        id = str(self.id)

        mfa_satisfied = self.mfa_satisfied

        reauth_until: str | Unset = UNSET
        if not isinstance(self.reauth_until, Unset):
            reauth_until = self.reauth_until.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "authenticated_at": authenticated_at,
                "id": id,
                "mfa_satisfied": mfa_satisfied,
            }
        )
        if reauth_until is not UNSET:
            field_dict["reauth_until"] = reauth_until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        authenticated_at = datetime.datetime.fromisoformat(d.pop("authenticated_at"))

        id = UUID(d.pop("id"))

        mfa_satisfied = d.pop("mfa_satisfied")

        _reauth_until = d.pop("reauth_until", UNSET)
        reauth_until: datetime.datetime | Unset
        if isinstance(_reauth_until, Unset):
            reauth_until = UNSET
        else:
            reauth_until = datetime.datetime.fromisoformat(_reauth_until)

        me_session = cls(
            authenticated_at=authenticated_at,
            id=id,
            mfa_satisfied=mfa_satisfied,
            reauth_until=reauth_until,
        )

        return me_session
