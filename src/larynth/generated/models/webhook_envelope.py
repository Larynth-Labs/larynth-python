from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.webhook_envelope_data import WebhookEnvelopeData


T = TypeVar("T", bound="WebhookEnvelope")


@_attrs_define
class WebhookEnvelope:
    """
    Attributes:
        api_version (str):
        created_at (datetime.datetime):
        data (WebhookEnvelopeData):
        id (str):
        tenant_id (UUID):
        timestamp (datetime.datetime): Same as created_at
        type_ (str):
    """

    api_version: str
    created_at: datetime.datetime
    data: WebhookEnvelopeData
    id: str
    tenant_id: UUID
    timestamp: datetime.datetime
    type_: str

    def to_dict(self) -> dict[str, Any]:
        api_version = self.api_version

        created_at = self.created_at.isoformat()

        data = self.data.to_dict()

        id = self.id

        tenant_id = str(self.tenant_id)

        timestamp = self.timestamp.isoformat()

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_version": api_version,
                "created_at": created_at,
                "data": data,
                "id": id,
                "tenant_id": tenant_id,
                "timestamp": timestamp,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.webhook_envelope_data import WebhookEnvelopeData

        d = dict(src_dict)
        api_version = d.pop("api_version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        data = WebhookEnvelopeData.from_dict(d.pop("data"))

        id = d.pop("id")

        tenant_id = UUID(d.pop("tenant_id"))

        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        type_ = d.pop("type")

        webhook_envelope = cls(
            api_version=api_version,
            created_at=created_at,
            data=data,
            id=id,
            tenant_id=tenant_id,
            timestamp=timestamp,
            type_=type_,
        )

        return webhook_envelope
