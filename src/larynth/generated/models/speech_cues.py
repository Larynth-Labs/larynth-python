from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.speech_cues_syntax import SpeechCuesSyntax, check_speech_cues_syntax
from ..types import UNSET, Unset

T = TypeVar("T", bound="SpeechCues")


@_attrs_define
class SpeechCues:
    """
    Attributes:
        fillers (bool): Written fillers such as um and uh sound natural
        syntax (SpeechCuesSyntax): How the voice's tags are written: square as [laughs], angle as <laugh>; none means
            words and punctuation only
        tags (list[str]): Non-verbal and emotion tags the voice performs, as names without brackets
        steering (list[str] | Unset): Tone lines the voice takes at the start of a reply, as names without brackets
    """

    fillers: bool
    syntax: SpeechCuesSyntax
    tags: list[str]
    steering: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        fillers = self.fillers

        syntax: str = self.syntax

        tags = self.tags

        steering: list[str] | Unset = UNSET
        if not isinstance(self.steering, Unset):
            steering = self.steering

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fillers": fillers,
                "syntax": syntax,
                "tags": tags,
            }
        )
        if steering is not UNSET:
            field_dict["steering"] = steering

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        fillers = d.pop("fillers")

        syntax = check_speech_cues_syntax(d.pop("syntax"))

        tags = cast(list[str], d.pop("tags"))

        steering = cast(list[str], d.pop("steering", UNSET))

        speech_cues = cls(
            fillers=fillers,
            syntax=syntax,
            tags=tags,
            steering=steering,
        )

        return speech_cues
