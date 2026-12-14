from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AnalyticsQuestionTopic")


@_attrs_define
class AnalyticsQuestionTopic:
    """
    Attributes:
        calls (int):
        example_call_ids (list[str]): Most recent calls first
        resolution_rate (float):
        resolved (int): Calls with outcome answered_question, booked_appointment or rescheduled, no unanswered question
            and no callback requested
        topic (str): Short label the analysis gave the question
    """

    calls: int
    example_call_ids: list[str]
    resolution_rate: float
    resolved: int
    topic: str

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        example_call_ids = self.example_call_ids

        resolution_rate = self.resolution_rate

        resolved = self.resolved

        topic = self.topic

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "example_call_ids": example_call_ids,
                "resolution_rate": resolution_rate,
                "resolved": resolved,
                "topic": topic,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        calls = d.pop("calls")

        example_call_ids = cast(list[str], d.pop("example_call_ids"))

        resolution_rate = d.pop("resolution_rate")

        resolved = d.pop("resolved")

        topic = d.pop("topic")

        analytics_question_topic = cls(
            calls=calls,
            example_call_ids=example_call_ids,
            resolution_rate=resolution_rate,
            resolved=resolved,
            topic=topic,
        )

        return analytics_question_topic
