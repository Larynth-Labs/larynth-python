from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.webhook_metadata_source import (
    WebhookMetadataSource,
    check_webhook_metadata_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookMetadata")


@_attrs_define
class WebhookMetadata:
    """
    Attributes:
        source (WebhookMetadataSource | Unset): Set by the Zapier, Make and n8n apps so the dashboard can label the
            endpoint
    """

    source: WebhookMetadataSource | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: WebhookMetadataSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_webhook_metadata_source(_source)

        webhook_metadata = cls(
            source=source,
        )

        return webhook_metadata
