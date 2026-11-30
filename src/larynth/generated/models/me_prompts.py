from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MePrompts")


@_attrs_define
class MePrompts:
    """
    Attributes:
        mfa_setup (bool): Owners and Admins without two-step
        terms_update (bool): The current Terms or Privacy Policy has not been accepted
    """

    mfa_setup: bool
    terms_update: bool

    def to_dict(self) -> dict[str, Any]:
        mfa_setup = self.mfa_setup

        terms_update = self.terms_update

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mfa_setup": mfa_setup,
                "terms_update": terms_update,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mfa_setup = d.pop("mfa_setup")

        terms_update = d.pop("terms_update")

        me_prompts = cls(
            mfa_setup=mfa_setup,
            terms_update=terms_update,
        )

        return me_prompts
