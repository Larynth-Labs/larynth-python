from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_webhook_request_event_types_item import (
    CreateWebhookRequestEventTypesItem,
    check_create_webhook_request_event_types_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_metadata import WebhookMetadata


T = TypeVar("T", bound="CreateWebhookRequest")


@_attrs_define
class CreateWebhookRequest:
    """
    Attributes:
        event_types (list[CreateWebhookRequestEventTypesItem]): Event types to deliver, or ["*"] for every event
        url (str):
        assistant_ids (list[str] | Unset): Deliver only events of these agents; omit for every agent
        description (str | Unset):
        metadata (WebhookMetadata | Unset):
    """

    event_types: list[CreateWebhookRequestEventTypesItem]
    url: str
    assistant_ids: list[str] | Unset = UNSET
    description: str | Unset = UNSET
    metadata: WebhookMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_types = []
        for event_types_item_data in self.event_types:
            event_types_item: str = event_types_item_data
            event_types.append(event_types_item)

        url = self.url

        assistant_ids: list[str] | Unset = UNSET
        if not isinstance(self.assistant_ids, Unset):
            assistant_ids = self.assistant_ids

        description = self.description

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "event_types": event_types,
                "url": url,
            }
        )
        if assistant_ids is not UNSET:
            field_dict["assistant_ids"] = assistant_ids
        if description is not UNSET:
            field_dict["description"] = description
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.webhook_metadata import WebhookMetadata

        d = dict(src_dict)
        event_types = []
        _event_types = d.pop("event_types")
        for event_types_item_data in _event_types:
            event_types_item = check_create_webhook_request_event_types_item(
                event_types_item_data
            )

            event_types.append(event_types_item)

        url = d.pop("url")

        assistant_ids = cast(list[str], d.pop("assistant_ids", UNSET))

        description = d.pop("description", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: WebhookMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = WebhookMetadata.from_dict(_metadata)

        create_webhook_request = cls(
            event_types=event_types,
            url=url,
            assistant_ids=assistant_ids,
            description=description,
            metadata=metadata,
        )

        return create_webhook_request
