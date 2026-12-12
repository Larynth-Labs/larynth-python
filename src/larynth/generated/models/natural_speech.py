from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.natural_speech_level import NaturalSpeechLevel, check_natural_speech_level
from ..types import UNSET, Unset

T = TypeVar("T", bound="NaturalSpeech")


@_attrs_define
class NaturalSpeech:
    """
    Attributes:
        level (NaturalSpeechLevel | Unset): light adds an imperfection to about half of replies and at most one
            expressive cue; medium adds imperfections to most replies and up to two cues. Unset is off
        thinking (bool | Unset): Say a short thinking phrase such as "Hmm, let me check" before checking something or
            calling a tool
    """

    level: NaturalSpeechLevel | Unset = UNSET
    thinking: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level

        thinking = self.thinking

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if level is not UNSET:
            field_dict["level"] = level
        if thinking is not UNSET:
            field_dict["thinking"] = thinking

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _level = d.pop("level", UNSET)
        level: NaturalSpeechLevel | Unset
        if isinstance(_level, Unset):
            level = UNSET
        else:
            level = check_natural_speech_level(_level)

        thinking = d.pop("thinking", UNSET)

        natural_speech = cls(
            level=level,
            thinking=thinking,
        )

        return natural_speech
