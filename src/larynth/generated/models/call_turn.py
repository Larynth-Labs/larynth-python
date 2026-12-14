from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.call_turn_barge_outcome import (
    CallTurnBargeOutcome,
    check_call_turn_barge_outcome,
)
from ..models.call_turn_filler import CallTurnFiller, check_call_turn_filler
from ..models.call_turn_spec_tts import CallTurnSpecTts, check_call_turn_spec_tts
from ..models.call_turn_speculation import (
    CallTurnSpeculation,
    check_call_turn_speculation,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CallTurn")


@_attrs_define
class CallTurn:
    """
    Attributes:
        barged_in (bool):
        created_at (datetime.datetime):
        from_interim (bool): Committed on interim STT text
        turn_index (int):
        agent_text (str | Unset): As played; truncated on barge-in
        backchannels (int | Unset): Caller backchannels ignored while the agent spoke
        barge_outcome (CallTurnBargeOutcome | Unset): After a barge-in candidate, whether the caller took the floor or
            the agent resumed
        eot_ms (float | Unset):
        eot_source (str | Unset):
        filler (CallTurnFiller | Unset): Filler played in this turn
        llm_ttft_ms (float | Unset):
        m2e_answer_ms (float | Unset): Speech end to the first non-filler agent audio
        m2e_engine_ms (float | Unset):
        spec_tts (CallTurnSpecTts | Unset): Speculative first-chunk TTS outcome
        speculation (CallTurnSpeculation | Unset):
        stt_final_ms (float | Unset):
        talkover_ms (float | Unset): Caller speech overlapping agent playout without a barge-in
        tts_ttfb_ms (float | Unset):
        user_text (str | Unset):
    """

    barged_in: bool
    created_at: datetime.datetime
    from_interim: bool
    turn_index: int
    agent_text: str | Unset = UNSET
    backchannels: int | Unset = UNSET
    barge_outcome: CallTurnBargeOutcome | Unset = UNSET
    eot_ms: float | Unset = UNSET
    eot_source: str | Unset = UNSET
    filler: CallTurnFiller | Unset = UNSET
    llm_ttft_ms: float | Unset = UNSET
    m2e_answer_ms: float | Unset = UNSET
    m2e_engine_ms: float | Unset = UNSET
    spec_tts: CallTurnSpecTts | Unset = UNSET
    speculation: CallTurnSpeculation | Unset = UNSET
    stt_final_ms: float | Unset = UNSET
    talkover_ms: float | Unset = UNSET
    tts_ttfb_ms: float | Unset = UNSET
    user_text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        barged_in = self.barged_in

        created_at = self.created_at.isoformat()

        from_interim = self.from_interim

        turn_index = self.turn_index

        agent_text = self.agent_text

        backchannels = self.backchannels

        barge_outcome: str | Unset = UNSET
        if not isinstance(self.barge_outcome, Unset):
            barge_outcome = self.barge_outcome

        eot_ms = self.eot_ms

        eot_source = self.eot_source

        filler: str | Unset = UNSET
        if not isinstance(self.filler, Unset):
            filler = self.filler

        llm_ttft_ms = self.llm_ttft_ms

        m2e_answer_ms = self.m2e_answer_ms

        m2e_engine_ms = self.m2e_engine_ms

        spec_tts: str | Unset = UNSET
        if not isinstance(self.spec_tts, Unset):
            spec_tts = self.spec_tts

        speculation: str | Unset = UNSET
        if not isinstance(self.speculation, Unset):
            speculation = self.speculation

        stt_final_ms = self.stt_final_ms

        talkover_ms = self.talkover_ms

        tts_ttfb_ms = self.tts_ttfb_ms

        user_text = self.user_text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "barged_in": barged_in,
                "created_at": created_at,
                "from_interim": from_interim,
                "turn_index": turn_index,
            }
        )
        if agent_text is not UNSET:
            field_dict["agent_text"] = agent_text
        if backchannels is not UNSET:
            field_dict["backchannels"] = backchannels
        if barge_outcome is not UNSET:
            field_dict["barge_outcome"] = barge_outcome
        if eot_ms is not UNSET:
            field_dict["eot_ms"] = eot_ms
        if eot_source is not UNSET:
            field_dict["eot_source"] = eot_source
        if filler is not UNSET:
            field_dict["filler"] = filler
        if llm_ttft_ms is not UNSET:
            field_dict["llm_ttft_ms"] = llm_ttft_ms
        if m2e_answer_ms is not UNSET:
            field_dict["m2e_answer_ms"] = m2e_answer_ms
        if m2e_engine_ms is not UNSET:
            field_dict["m2e_engine_ms"] = m2e_engine_ms
        if spec_tts is not UNSET:
            field_dict["spec_tts"] = spec_tts
        if speculation is not UNSET:
            field_dict["speculation"] = speculation
        if stt_final_ms is not UNSET:
            field_dict["stt_final_ms"] = stt_final_ms
        if talkover_ms is not UNSET:
            field_dict["talkover_ms"] = talkover_ms
        if tts_ttfb_ms is not UNSET:
            field_dict["tts_ttfb_ms"] = tts_ttfb_ms
        if user_text is not UNSET:
            field_dict["user_text"] = user_text

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        barged_in = d.pop("barged_in")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        from_interim = d.pop("from_interim")

        turn_index = d.pop("turn_index")

        agent_text = d.pop("agent_text", UNSET)

        backchannels = d.pop("backchannels", UNSET)

        _barge_outcome = d.pop("barge_outcome", UNSET)
        barge_outcome: CallTurnBargeOutcome | Unset
        if isinstance(_barge_outcome, Unset):
            barge_outcome = UNSET
        else:
            barge_outcome = check_call_turn_barge_outcome(_barge_outcome)

        eot_ms = d.pop("eot_ms", UNSET)

        eot_source = d.pop("eot_source", UNSET)

        _filler = d.pop("filler", UNSET)
        filler: CallTurnFiller | Unset
        if isinstance(_filler, Unset):
            filler = UNSET
        else:
            filler = check_call_turn_filler(_filler)

        llm_ttft_ms = d.pop("llm_ttft_ms", UNSET)

        m2e_answer_ms = d.pop("m2e_answer_ms", UNSET)

        m2e_engine_ms = d.pop("m2e_engine_ms", UNSET)

        _spec_tts = d.pop("spec_tts", UNSET)
        spec_tts: CallTurnSpecTts | Unset
        if isinstance(_spec_tts, Unset):
            spec_tts = UNSET
        else:
            spec_tts = check_call_turn_spec_tts(_spec_tts)

        _speculation = d.pop("speculation", UNSET)
        speculation: CallTurnSpeculation | Unset
        if isinstance(_speculation, Unset):
            speculation = UNSET
        else:
            speculation = check_call_turn_speculation(_speculation)

        stt_final_ms = d.pop("stt_final_ms", UNSET)

        talkover_ms = d.pop("talkover_ms", UNSET)

        tts_ttfb_ms = d.pop("tts_ttfb_ms", UNSET)

        user_text = d.pop("user_text", UNSET)

        call_turn = cls(
            barged_in=barged_in,
            created_at=created_at,
            from_interim=from_interim,
            turn_index=turn_index,
            agent_text=agent_text,
            backchannels=backchannels,
            barge_outcome=barge_outcome,
            eot_ms=eot_ms,
            eot_source=eot_source,
            filler=filler,
            llm_ttft_ms=llm_ttft_ms,
            m2e_answer_ms=m2e_answer_ms,
            m2e_engine_ms=m2e_engine_ms,
            spec_tts=spec_tts,
            speculation=speculation,
            stt_final_ms=stt_final_ms,
            talkover_ms=talkover_ms,
            tts_ttfb_ms=tts_ttfb_ms,
            user_text=user_text,
        )

        return call_turn
