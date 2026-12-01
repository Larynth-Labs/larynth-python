from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.me_prompts import MePrompts
    from ..models.me_session import MeSession
    from ..models.user import User
    from ..models.workspace_summary import WorkspaceSummary


T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        memberships (list[WorkspaceSummary]):
        operator (bool):
        permissions (list[str]): Actions allowed in this workspace
        prompts (MePrompts):
        session (MeSession):
        user (User):
        key_id (str | Unset): API key callers only: the public key id from lx_<key_id>_<secret>
        key_name (str | Unset): API key callers only
        scopes (list[str] | Unset): API key callers only
        tenant_id (UUID | Unset): The workspace of the session or API key
        tenant_name (str | Unset):
        workspace (WorkspaceSummary | Unset):
    """

    memberships: list[WorkspaceSummary]
    operator: bool
    permissions: list[str]
    prompts: MePrompts
    session: MeSession
    user: User
    key_id: str | Unset = UNSET
    key_name: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    tenant_id: UUID | Unset = UNSET
    tenant_name: str | Unset = UNSET
    workspace: WorkspaceSummary | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        memberships = []
        for memberships_item_data in self.memberships:
            memberships_item = memberships_item_data.to_dict()
            memberships.append(memberships_item)

        operator = self.operator

        permissions = self.permissions

        prompts = self.prompts.to_dict()

        session = self.session.to_dict()

        user = self.user.to_dict()

        key_id = self.key_id

        key_name = self.key_name

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        tenant_id: str | Unset = UNSET
        if not isinstance(self.tenant_id, Unset):
            tenant_id = str(self.tenant_id)

        tenant_name = self.tenant_name

        workspace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace, Unset):
            workspace = self.workspace.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "memberships": memberships,
                "operator": operator,
                "permissions": permissions,
                "prompts": prompts,
                "session": session,
                "user": user,
            }
        )
        if key_id is not UNSET:
            field_dict["key_id"] = key_id
        if key_name is not UNSET:
            field_dict["key_name"] = key_name
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if tenant_name is not UNSET:
            field_dict["tenant_name"] = tenant_name
        if workspace is not UNSET:
            field_dict["workspace"] = workspace

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.me_prompts import MePrompts
        from ..models.me_session import MeSession
        from ..models.user import User
        from ..models.workspace_summary import WorkspaceSummary

        d = dict(src_dict)
        memberships = []
        _memberships = d.pop("memberships")
        for memberships_item_data in _memberships:
            memberships_item = WorkspaceSummary.from_dict(memberships_item_data)

            memberships.append(memberships_item)

        operator = d.pop("operator")

        permissions = cast(list[str], d.pop("permissions"))

        prompts = MePrompts.from_dict(d.pop("prompts"))

        session = MeSession.from_dict(d.pop("session"))

        user = User.from_dict(d.pop("user"))

        key_id = d.pop("key_id", UNSET)

        key_name = d.pop("key_name", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        _tenant_id = d.pop("tenant_id", UNSET)
        tenant_id: UUID | Unset
        if isinstance(_tenant_id, Unset):
            tenant_id = UNSET
        else:
            tenant_id = UUID(_tenant_id)

        tenant_name = d.pop("tenant_name", UNSET)

        _workspace = d.pop("workspace", UNSET)
        workspace: WorkspaceSummary | Unset
        if isinstance(_workspace, Unset):
            workspace = UNSET
        else:
            workspace = WorkspaceSummary.from_dict(_workspace)

        me = cls(
            memberships=memberships,
            operator=operator,
            permissions=permissions,
            prompts=prompts,
            session=session,
            user=user,
            key_id=key_id,
            key_name=key_name,
            scopes=scopes,
            tenant_id=tenant_id,
            tenant_name=tenant_name,
            workspace=workspace,
        )

        return me
