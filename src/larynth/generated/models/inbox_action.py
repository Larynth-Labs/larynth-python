from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.inbox_action_key import InboxActionKey, check_inbox_action_key
from ..models.inbox_action_reason import InboxActionReason, check_inbox_action_reason
from ..types import UNSET, Unset

T = TypeVar("T", bound="InboxAction")


@_attrs_define
class InboxAction:
    """
    Attributes:
        disabled (bool):
        key (InboxActionKey):
        reason (InboxActionReason | Unset):
    """

    disabled: bool
    key: InboxActionKey
    reason: InboxActionReason | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        disabled = self.disabled

        key: str = self.key

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "disabled": disabled,
                "key": key,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        disabled = d.pop("disabled")

        key = check_inbox_action_key(d.pop("key"))

        _reason = d.pop("reason", UNSET)
        reason: InboxActionReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_inbox_action_reason(_reason)

        inbox_action = cls(
            disabled=disabled,
            key=key,
            reason=reason,
        )

        return inbox_action
