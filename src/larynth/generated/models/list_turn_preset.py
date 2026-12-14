from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.list_turn_preset_default_listener_words import (
        ListTurnPresetDefaultListenerWords,
    )
    from ..models.turn_preset import TurnPreset


T = TypeVar("T", bound="ListTurnPreset")


@_attrs_define
class ListTurnPreset:
    """
    Attributes:
        data (list[TurnPreset]):
        default_listener_words (ListTurnPresetDefaultListenerWords): Platform default listener words by language code;
            call_handling.listener_words starts from the list of the agent language. Languages without a list have no
            default
    """

    data: list[TurnPreset]
    default_listener_words: ListTurnPresetDefaultListenerWords

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        default_listener_words = self.default_listener_words.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "default_listener_words": default_listener_words,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_turn_preset_default_listener_words import (
            ListTurnPresetDefaultListenerWords,
        )
        from ..models.turn_preset import TurnPreset

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = TurnPreset.from_dict(data_item_data)

            data.append(data_item)

        default_listener_words = ListTurnPresetDefaultListenerWords.from_dict(
            d.pop("default_listener_words")
        )

        list_turn_preset = cls(
            data=data,
            default_listener_words=default_listener_words,
        )

        return list_turn_preset
