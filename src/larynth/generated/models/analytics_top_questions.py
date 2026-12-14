from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.analytics_question_topic import AnalyticsQuestionTopic


T = TypeVar("T", bound="AnalyticsTopQuestions")


@_attrs_define
class AnalyticsTopQuestions:
    """
    Attributes:
        data (list[AnalyticsQuestionTopic]):
        from_ (datetime.date):
        timezone (str):
        to (datetime.date):
    """

    data: list[AnalyticsQuestionTopic]
    from_: datetime.date
    timezone: str
    to: datetime.date

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        from_ = self.from_.isoformat()

        timezone = self.timezone

        to = self.to.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "from": from_,
                "timezone": timezone,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analytics_question_topic import AnalyticsQuestionTopic

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = AnalyticsQuestionTopic.from_dict(data_item_data)

            data.append(data_item)

        from_ = datetime.date.fromisoformat(d.pop("from"))

        timezone = d.pop("timezone")

        to = datetime.date.fromisoformat(d.pop("to"))

        analytics_top_questions = cls(
            data=data,
            from_=from_,
            timezone=timezone,
            to=to,
        )

        return analytics_top_questions
