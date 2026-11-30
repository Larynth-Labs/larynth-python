from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.inbox_params_alert import InboxParamsAlert, check_inbox_params_alert
from ..models.inbox_params_request_kind import (
    InboxParamsRequestKind,
    check_inbox_params_request_kind,
)
from ..models.inbox_params_tool_kind import (
    InboxParamsToolKind,
    check_inbox_params_tool_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inbox_caller import InboxCaller
    from ..models.inbox_snippet import InboxSnippet


T = TypeVar("T", bound="InboxParams")


@_attrs_define
class InboxParams:
    """
    Attributes:
        alert (InboxParamsAlert | Unset):
        balance_micro (int | Unset):
        booking_id (UUID | Unset): booking_confirm: the booking to confirm or decline; booking_changed: the booking
            changed by phone
        callback_by (str | Unset): As the caller said it, for example "before 10"
        callers (list[InboxCaller] | Unset):
        campaign_name (str | Unset):
        opt_outs (int | Unset):
        pause_reason (str | Unset):
        pending_calls (int | Unset):
        question (str | Unset):
        request_amount_micro (int | Unset):
        request_kind (InboxParamsRequestKind | Unset):
        runway_days (float | Unset):
        snippet (InboxSnippet | Unset):
        summary (str | Unset):
        tool_id (UUID | Unset): tool_disconnected and tool_changed: the workspace or MCP tool
        tool_kind (InboxParamsToolKind | Unset):
        tool_name (str | Unset):
    """

    alert: InboxParamsAlert | Unset = UNSET
    balance_micro: int | Unset = UNSET
    booking_id: UUID | Unset = UNSET
    callback_by: str | Unset = UNSET
    callers: list[InboxCaller] | Unset = UNSET
    campaign_name: str | Unset = UNSET
    opt_outs: int | Unset = UNSET
    pause_reason: str | Unset = UNSET
    pending_calls: int | Unset = UNSET
    question: str | Unset = UNSET
    request_amount_micro: int | Unset = UNSET
    request_kind: InboxParamsRequestKind | Unset = UNSET
    runway_days: float | Unset = UNSET
    snippet: InboxSnippet | Unset = UNSET
    summary: str | Unset = UNSET
    tool_id: UUID | Unset = UNSET
    tool_kind: InboxParamsToolKind | Unset = UNSET
    tool_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        alert: str | Unset = UNSET
        if not isinstance(self.alert, Unset):
            alert = self.alert

        balance_micro = self.balance_micro

        booking_id: str | Unset = UNSET
        if not isinstance(self.booking_id, Unset):
            booking_id = str(self.booking_id)

        callback_by = self.callback_by

        callers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.callers, Unset):
            callers = []
            for callers_item_data in self.callers:
                callers_item = callers_item_data.to_dict()
                callers.append(callers_item)

        campaign_name = self.campaign_name

        opt_outs = self.opt_outs

        pause_reason = self.pause_reason

        pending_calls = self.pending_calls

        question = self.question

        request_amount_micro = self.request_amount_micro

        request_kind: str | Unset = UNSET
        if not isinstance(self.request_kind, Unset):
            request_kind = self.request_kind

        runway_days = self.runway_days

        snippet: dict[str, Any] | Unset = UNSET
        if not isinstance(self.snippet, Unset):
            snippet = self.snippet.to_dict()

        summary = self.summary

        tool_id: str | Unset = UNSET
        if not isinstance(self.tool_id, Unset):
            tool_id = str(self.tool_id)

        tool_kind: str | Unset = UNSET
        if not isinstance(self.tool_kind, Unset):
            tool_kind = self.tool_kind

        tool_name = self.tool_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if alert is not UNSET:
            field_dict["alert"] = alert
        if balance_micro is not UNSET:
            field_dict["balance_micro"] = balance_micro
        if booking_id is not UNSET:
            field_dict["booking_id"] = booking_id
        if callback_by is not UNSET:
            field_dict["callback_by"] = callback_by
        if callers is not UNSET:
            field_dict["callers"] = callers
        if campaign_name is not UNSET:
            field_dict["campaign_name"] = campaign_name
        if opt_outs is not UNSET:
            field_dict["opt_outs"] = opt_outs
        if pause_reason is not UNSET:
            field_dict["pause_reason"] = pause_reason
        if pending_calls is not UNSET:
            field_dict["pending_calls"] = pending_calls
        if question is not UNSET:
            field_dict["question"] = question
        if request_amount_micro is not UNSET:
            field_dict["request_amount_micro"] = request_amount_micro
        if request_kind is not UNSET:
            field_dict["request_kind"] = request_kind
        if runway_days is not UNSET:
            field_dict["runway_days"] = runway_days
        if snippet is not UNSET:
            field_dict["snippet"] = snippet
        if summary is not UNSET:
            field_dict["summary"] = summary
        if tool_id is not UNSET:
            field_dict["tool_id"] = tool_id
        if tool_kind is not UNSET:
            field_dict["tool_kind"] = tool_kind
        if tool_name is not UNSET:
            field_dict["tool_name"] = tool_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inbox_caller import InboxCaller
        from ..models.inbox_snippet import InboxSnippet

        d = dict(src_dict)
        _alert = d.pop("alert", UNSET)
        alert: InboxParamsAlert | Unset
        if isinstance(_alert, Unset):
            alert = UNSET
        else:
            alert = check_inbox_params_alert(_alert)

        balance_micro = d.pop("balance_micro", UNSET)

        _booking_id = d.pop("booking_id", UNSET)
        booking_id: UUID | Unset
        if isinstance(_booking_id, Unset):
            booking_id = UNSET
        else:
            booking_id = UUID(_booking_id)

        callback_by = d.pop("callback_by", UNSET)

        _callers = d.pop("callers", UNSET)
        callers: list[InboxCaller] | Unset = UNSET
        if _callers is not UNSET:
            callers = []
            for callers_item_data in _callers:
                callers_item = InboxCaller.from_dict(callers_item_data)

                callers.append(callers_item)

        campaign_name = d.pop("campaign_name", UNSET)

        opt_outs = d.pop("opt_outs", UNSET)

        pause_reason = d.pop("pause_reason", UNSET)

        pending_calls = d.pop("pending_calls", UNSET)

        question = d.pop("question", UNSET)

        request_amount_micro = d.pop("request_amount_micro", UNSET)

        _request_kind = d.pop("request_kind", UNSET)
        request_kind: InboxParamsRequestKind | Unset
        if isinstance(_request_kind, Unset):
            request_kind = UNSET
        else:
            request_kind = check_inbox_params_request_kind(_request_kind)

        runway_days = d.pop("runway_days", UNSET)

        _snippet = d.pop("snippet", UNSET)
        snippet: InboxSnippet | Unset
        if isinstance(_snippet, Unset):
            snippet = UNSET
        else:
            snippet = InboxSnippet.from_dict(_snippet)

        summary = d.pop("summary", UNSET)

        _tool_id = d.pop("tool_id", UNSET)
        tool_id: UUID | Unset
        if isinstance(_tool_id, Unset):
            tool_id = UNSET
        else:
            tool_id = UUID(_tool_id)

        _tool_kind = d.pop("tool_kind", UNSET)
        tool_kind: InboxParamsToolKind | Unset
        if isinstance(_tool_kind, Unset):
            tool_kind = UNSET
        else:
            tool_kind = check_inbox_params_tool_kind(_tool_kind)

        tool_name = d.pop("tool_name", UNSET)

        inbox_params = cls(
            alert=alert,
            balance_micro=balance_micro,
            booking_id=booking_id,
            callback_by=callback_by,
            callers=callers,
            campaign_name=campaign_name,
            opt_outs=opt_outs,
            pause_reason=pause_reason,
            pending_calls=pending_calls,
            question=question,
            request_amount_micro=request_amount_micro,
            request_kind=request_kind,
            runway_days=runway_days,
            snippet=snippet,
            summary=summary,
            tool_id=tool_id,
            tool_kind=tool_kind,
            tool_name=tool_name,
        )

        return inbox_params
