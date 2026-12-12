from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BookingCounts")


@_attrs_define
class BookingCounts:
    """
    Attributes:
        needs_check (int): bookings whose calendar outcome is unknown
        pending_approval (int): bookings waiting for the owner's approval
        upcoming (int): confirmed bookings that have not started
    """

    needs_check: int
    pending_approval: int
    upcoming: int

    def to_dict(self) -> dict[str, Any]:
        needs_check = self.needs_check

        pending_approval = self.pending_approval

        upcoming = self.upcoming

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "needs_check": needs_check,
                "pending_approval": pending_approval,
                "upcoming": upcoming,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        needs_check = d.pop("needs_check")

        pending_approval = d.pop("pending_approval")

        upcoming = d.pop("upcoming")

        booking_counts = cls(
            needs_check=needs_check,
            pending_approval=pending_approval,
            upcoming=upcoming,
        )

        return booking_counts
