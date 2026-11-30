from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.inbox_item_group import InboxItemGroup, check_inbox_item_group
from ..models.inbox_item_kind import InboxItemKind, check_inbox_item_kind
from ..models.inbox_item_state import InboxItemState, check_inbox_item_state
from ..models.inbox_item_tone import InboxItemTone, check_inbox_item_tone
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inbox_action import InboxAction
    from ..models.inbox_contact import InboxContact
    from ..models.inbox_done import InboxDone
    from ..models.inbox_params import InboxParams
    from ..models.inbox_user import InboxUser


T = TypeVar("T", bound="InboxItem")


@_attrs_define
class InboxItem:
    """
    Attributes:
        actions (list[InboxAction]):
        created_at (datetime.datetime):
        group (InboxItemGroup):
        id (UUID):
        kind (InboxItemKind):
        params (InboxParams):
        state (InboxItemState):
        tone (InboxItemTone):
        updated_at (datetime.datetime):
        assigned_to (InboxUser | Unset):
        assistant_id (UUID | Unset):
        call_id (str | Unset):
        campaign_id (UUID | Unset):
        contact (InboxContact | Unset):
        done (InboxDone | Unset):
        due_by (datetime.datetime | Unset):
        note (str | Unset):
        snoozed_until (datetime.datetime | Unset):
        spending_request_id (UUID | Unset):
    """

    actions: list[InboxAction]
    created_at: datetime.datetime
    group: InboxItemGroup
    id: UUID
    kind: InboxItemKind
    params: InboxParams
    state: InboxItemState
    tone: InboxItemTone
    updated_at: datetime.datetime
    assigned_to: InboxUser | Unset = UNSET
    assistant_id: UUID | Unset = UNSET
    call_id: str | Unset = UNSET
    campaign_id: UUID | Unset = UNSET
    contact: InboxContact | Unset = UNSET
    done: InboxDone | Unset = UNSET
    due_by: datetime.datetime | Unset = UNSET
    note: str | Unset = UNSET
    snoozed_until: datetime.datetime | Unset = UNSET
    spending_request_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)

        created_at = self.created_at.isoformat()

        group: str = self.group

        id = str(self.id)

        kind: str = self.kind

        params = self.params.to_dict()

        state: str = self.state

        tone: str = self.tone

        updated_at = self.updated_at.isoformat()

        assigned_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assigned_to, Unset):
            assigned_to = self.assigned_to.to_dict()

        assistant_id: str | Unset = UNSET
        if not isinstance(self.assistant_id, Unset):
            assistant_id = str(self.assistant_id)

        call_id = self.call_id

        campaign_id: str | Unset = UNSET
        if not isinstance(self.campaign_id, Unset):
            campaign_id = str(self.campaign_id)

        contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contact, Unset):
            contact = self.contact.to_dict()

        done: dict[str, Any] | Unset = UNSET
        if not isinstance(self.done, Unset):
            done = self.done.to_dict()

        due_by: str | Unset = UNSET
        if not isinstance(self.due_by, Unset):
            due_by = self.due_by.isoformat()

        note = self.note

        snoozed_until: str | Unset = UNSET
        if not isinstance(self.snoozed_until, Unset):
            snoozed_until = self.snoozed_until.isoformat()

        spending_request_id: str | Unset = UNSET
        if not isinstance(self.spending_request_id, Unset):
            spending_request_id = str(self.spending_request_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actions": actions,
                "created_at": created_at,
                "group": group,
                "id": id,
                "kind": kind,
                "params": params,
                "state": state,
                "tone": tone,
                "updated_at": updated_at,
            }
        )
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to
        if assistant_id is not UNSET:
            field_dict["assistant_id"] = assistant_id
        if call_id is not UNSET:
            field_dict["call_id"] = call_id
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id
        if contact is not UNSET:
            field_dict["contact"] = contact
        if done is not UNSET:
            field_dict["done"] = done
        if due_by is not UNSET:
            field_dict["due_by"] = due_by
        if note is not UNSET:
            field_dict["note"] = note
        if snoozed_until is not UNSET:
            field_dict["snoozed_until"] = snoozed_until
        if spending_request_id is not UNSET:
            field_dict["spending_request_id"] = spending_request_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inbox_action import InboxAction
        from ..models.inbox_contact import InboxContact
        from ..models.inbox_done import InboxDone
        from ..models.inbox_params import InboxParams
        from ..models.inbox_user import InboxUser

        d = dict(src_dict)
        actions = []
        _actions = d.pop("actions")
        for actions_item_data in _actions:
            actions_item = InboxAction.from_dict(actions_item_data)

            actions.append(actions_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        group = check_inbox_item_group(d.pop("group"))

        id = UUID(d.pop("id"))

        kind = check_inbox_item_kind(d.pop("kind"))

        params = InboxParams.from_dict(d.pop("params"))

        state = check_inbox_item_state(d.pop("state"))

        tone = check_inbox_item_tone(d.pop("tone"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _assigned_to = d.pop("assigned_to", UNSET)
        assigned_to: InboxUser | Unset
        if isinstance(_assigned_to, Unset):
            assigned_to = UNSET
        else:
            assigned_to = InboxUser.from_dict(_assigned_to)

        _assistant_id = d.pop("assistant_id", UNSET)
        assistant_id: UUID | Unset
        if isinstance(_assistant_id, Unset):
            assistant_id = UNSET
        else:
            assistant_id = UUID(_assistant_id)

        call_id = d.pop("call_id", UNSET)

        _campaign_id = d.pop("campaign_id", UNSET)
        campaign_id: UUID | Unset
        if isinstance(_campaign_id, Unset):
            campaign_id = UNSET
        else:
            campaign_id = UUID(_campaign_id)

        _contact = d.pop("contact", UNSET)
        contact: InboxContact | Unset
        if isinstance(_contact, Unset):
            contact = UNSET
        else:
            contact = InboxContact.from_dict(_contact)

        _done = d.pop("done", UNSET)
        done: InboxDone | Unset
        if isinstance(_done, Unset):
            done = UNSET
        else:
            done = InboxDone.from_dict(_done)

        _due_by = d.pop("due_by", UNSET)
        due_by: datetime.datetime | Unset
        if isinstance(_due_by, Unset):
            due_by = UNSET
        else:
            due_by = datetime.datetime.fromisoformat(_due_by)

        note = d.pop("note", UNSET)

        _snoozed_until = d.pop("snoozed_until", UNSET)
        snoozed_until: datetime.datetime | Unset
        if isinstance(_snoozed_until, Unset):
            snoozed_until = UNSET
        else:
            snoozed_until = datetime.datetime.fromisoformat(_snoozed_until)

        _spending_request_id = d.pop("spending_request_id", UNSET)
        spending_request_id: UUID | Unset
        if isinstance(_spending_request_id, Unset):
            spending_request_id = UNSET
        else:
            spending_request_id = UUID(_spending_request_id)

        inbox_item = cls(
            actions=actions,
            created_at=created_at,
            group=group,
            id=id,
            kind=kind,
            params=params,
            state=state,
            tone=tone,
            updated_at=updated_at,
            assigned_to=assigned_to,
            assistant_id=assistant_id,
            call_id=call_id,
            campaign_id=campaign_id,
            contact=contact,
            done=done,
            due_by=due_by,
            note=note,
            snoozed_until=snoozed_until,
            spending_request_id=spending_request_id,
        )

        return inbox_item
