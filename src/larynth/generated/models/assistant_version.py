from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.assistant_version_agent_type import (
    AssistantVersionAgentType,
    check_assistant_version_agent_type,
)
from ..models.assistant_version_mode import (
    AssistantVersionMode,
    check_assistant_version_mode,
)
from ..models.assistant_version_transfer_fallback import (
    AssistantVersionTransferFallback,
    check_assistant_version_transfer_fallback,
)
from ..models.assistant_version_turn_preset import (
    AssistantVersionTurnPreset,
    check_assistant_version_turn_preset,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.assistant_tool import AssistantTool
    from ..models.assistant_version_language_voices import (
        AssistantVersionLanguageVoices,
    )
    from ..models.assistant_version_llm_params import AssistantVersionLlmParams
    from ..models.assistant_version_s2s_params import AssistantVersionS2SParams
    from ..models.assistant_version_stt_params import AssistantVersionSttParams
    from ..models.assistant_version_tts_params import AssistantVersionTtsParams
    from ..models.call_handling import CallHandling
    from ..models.disclosure_spec import DisclosureSpec
    from ..models.flow_spec import FlowSpec
    from ..models.greeting_audio import GreetingAudio
    from ..models.guardrails_spec import GuardrailsSpec
    from ..models.interruption_profile import InterruptionProfile
    from ..models.latency_settings import LatencySettings
    from ..models.natural_speech import NaturalSpeech
    from ..models.post_call_settings import PostCallSettings
    from ..models.turn_profile import TurnProfile
    from ..models.vocabulary import Vocabulary
    from ..models.voice_ref import VoiceRef


T = TypeVar("T", bound="AssistantVersion")


@_attrs_define
class AssistantVersion:
    """
    Attributes:
        assistant_id (UUID):
        created_at (datetime.datetime):
        created_by (str):
        greeting_text (str):
        id (UUID):
        language (str):
        mode (AssistantVersionMode):
        system_prompt (str):
        version (int):
        agent_type (AssistantVersionAgentType | Unset): Unset is single_prompt; a flow on mode s2s publishes only on a
            live model with flows_live
        call_handling (CallHandling | Unset):
        denoise (bool | Unset):
        disclosure (DisclosureSpec | Unset):
        fillers (list[str] | Unset):
        flow (FlowSpec | Unset):
        greeting_audio (GreetingAudio | Unset):
        guardrails (GuardrailsSpec | Unset):
        interruption_profile (InterruptionProfile | Unset):
        knowledge_base_ids (list[str] | Unset): Knowledge bases the assistant can search with the search_knowledge tool;
            each must be ready when the version is published
        language_voices (AssistantVersionLanguageVoices | Unset): Voice id per languages_extra entry, on the same tts
            model; unset uses the main voice when it speaks the language
        languages_extra (list[str] | Unset): Languages the agent switches to when the caller speaks them; only languages
            the catalog marks switchable
        latency (LatencySettings | Unset):
        llm_fallback_model_ids (list[str] | Unset):
        llm_model_id (UUID | Unset): Required for cascade
        llm_params (AssistantVersionLlmParams | Unset):
        max_call_seconds (int | Unset):  Default: 1800.
        natural_speech (NaturalSpeech | Unset):
        post_call (PostCallSettings | Unset):
        published_at (datetime.datetime | Unset):
        s2s_fallback_model_ids (list[str] | Unset): Live models tried in order when the s2s model fails to start or
            drops mid-call
        s2s_model_id (UUID | Unset): Required for s2s
        s2s_params (AssistantVersionS2SParams | Unset):
        stt_fallback_model_ids (list[str] | Unset):
        stt_model_id (UUID | Unset): Required for cascade
        stt_params (AssistantVersionSttParams | Unset):
        tools (list[AssistantTool] | Unset):
        transfer_fallback (AssistantVersionTransferFallback | Unset): What happens when nobody picks up a transfer
        tts_fallback_model_ids (list[str] | Unset):
        tts_model_id (UUID | Unset): Required for cascade
        tts_params (AssistantVersionTtsParams | Unset):
        tts_voice (VoiceRef | Unset):
        tts_voice_id (UUID | Unset): Required for cascade unless tts_voice is given
        turn_preset (AssistantVersionTurnPreset | Unset): Turn-taking preset from listTurnPresets; custom means
            turn_profile and interruption_profile hold the advanced values. Unset is balanced
        turn_profile (TurnProfile | Unset):
        vocabulary (Vocabulary | Unset):
    """

    assistant_id: UUID
    created_at: datetime.datetime
    created_by: str
    greeting_text: str
    id: UUID
    language: str
    mode: AssistantVersionMode
    system_prompt: str
    version: int
    agent_type: AssistantVersionAgentType | Unset = UNSET
    call_handling: CallHandling | Unset = UNSET
    denoise: bool | Unset = UNSET
    disclosure: DisclosureSpec | Unset = UNSET
    fillers: list[str] | Unset = UNSET
    flow: FlowSpec | Unset = UNSET
    greeting_audio: GreetingAudio | Unset = UNSET
    guardrails: GuardrailsSpec | Unset = UNSET
    interruption_profile: InterruptionProfile | Unset = UNSET
    knowledge_base_ids: list[str] | Unset = UNSET
    language_voices: AssistantVersionLanguageVoices | Unset = UNSET
    languages_extra: list[str] | Unset = UNSET
    latency: LatencySettings | Unset = UNSET
    llm_fallback_model_ids: list[str] | Unset = UNSET
    llm_model_id: UUID | Unset = UNSET
    llm_params: AssistantVersionLlmParams | Unset = UNSET
    max_call_seconds: int | Unset = 1800
    natural_speech: NaturalSpeech | Unset = UNSET
    post_call: PostCallSettings | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    s2s_fallback_model_ids: list[str] | Unset = UNSET
    s2s_model_id: UUID | Unset = UNSET
    s2s_params: AssistantVersionS2SParams | Unset = UNSET
    stt_fallback_model_ids: list[str] | Unset = UNSET
    stt_model_id: UUID | Unset = UNSET
    stt_params: AssistantVersionSttParams | Unset = UNSET
    tools: list[AssistantTool] | Unset = UNSET
    transfer_fallback: AssistantVersionTransferFallback | Unset = UNSET
    tts_fallback_model_ids: list[str] | Unset = UNSET
    tts_model_id: UUID | Unset = UNSET
    tts_params: AssistantVersionTtsParams | Unset = UNSET
    tts_voice: VoiceRef | Unset = UNSET
    tts_voice_id: UUID | Unset = UNSET
    turn_preset: AssistantVersionTurnPreset | Unset = UNSET
    turn_profile: TurnProfile | Unset = UNSET
    vocabulary: Vocabulary | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        assistant_id = str(self.assistant_id)

        created_at = self.created_at.isoformat()

        created_by = self.created_by

        greeting_text = self.greeting_text

        id = str(self.id)

        language = self.language

        mode: str = self.mode

        system_prompt = self.system_prompt

        version = self.version

        agent_type: str | Unset = UNSET
        if not isinstance(self.agent_type, Unset):
            agent_type = self.agent_type

        call_handling: dict[str, Any] | Unset = UNSET
        if not isinstance(self.call_handling, Unset):
            call_handling = self.call_handling.to_dict()

        denoise = self.denoise

        disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.disclosure, Unset):
            disclosure = self.disclosure.to_dict()

        fillers: list[str] | Unset = UNSET
        if not isinstance(self.fillers, Unset):
            fillers = self.fillers

        flow: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flow, Unset):
            flow = self.flow.to_dict()

        greeting_audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.greeting_audio, Unset):
            greeting_audio = self.greeting_audio.to_dict()

        guardrails: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guardrails, Unset):
            guardrails = self.guardrails.to_dict()

        interruption_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interruption_profile, Unset):
            interruption_profile = self.interruption_profile.to_dict()

        knowledge_base_ids: list[str] | Unset = UNSET
        if not isinstance(self.knowledge_base_ids, Unset):
            knowledge_base_ids = self.knowledge_base_ids

        language_voices: dict[str, Any] | Unset = UNSET
        if not isinstance(self.language_voices, Unset):
            language_voices = self.language_voices.to_dict()

        languages_extra: list[str] | Unset = UNSET
        if not isinstance(self.languages_extra, Unset):
            languages_extra = self.languages_extra

        latency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latency, Unset):
            latency = self.latency.to_dict()

        llm_fallback_model_ids: list[str] | Unset = UNSET
        if not isinstance(self.llm_fallback_model_ids, Unset):
            llm_fallback_model_ids = self.llm_fallback_model_ids

        llm_model_id: str | Unset = UNSET
        if not isinstance(self.llm_model_id, Unset):
            llm_model_id = str(self.llm_model_id)

        llm_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.llm_params, Unset):
            llm_params = self.llm_params.to_dict()

        max_call_seconds = self.max_call_seconds

        natural_speech: dict[str, Any] | Unset = UNSET
        if not isinstance(self.natural_speech, Unset):
            natural_speech = self.natural_speech.to_dict()

        post_call: dict[str, Any] | Unset = UNSET
        if not isinstance(self.post_call, Unset):
            post_call = self.post_call.to_dict()

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        s2s_fallback_model_ids: list[str] | Unset = UNSET
        if not isinstance(self.s2s_fallback_model_ids, Unset):
            s2s_fallback_model_ids = self.s2s_fallback_model_ids

        s2s_model_id: str | Unset = UNSET
        if not isinstance(self.s2s_model_id, Unset):
            s2s_model_id = str(self.s2s_model_id)

        s2s_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s2s_params, Unset):
            s2s_params = self.s2s_params.to_dict()

        stt_fallback_model_ids: list[str] | Unset = UNSET
        if not isinstance(self.stt_fallback_model_ids, Unset):
            stt_fallback_model_ids = self.stt_fallback_model_ids

        stt_model_id: str | Unset = UNSET
        if not isinstance(self.stt_model_id, Unset):
            stt_model_id = str(self.stt_model_id)

        stt_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stt_params, Unset):
            stt_params = self.stt_params.to_dict()

        tools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tools, Unset):
            tools = []
            for tools_item_data in self.tools:
                tools_item = tools_item_data.to_dict()
                tools.append(tools_item)

        transfer_fallback: str | Unset = UNSET
        if not isinstance(self.transfer_fallback, Unset):
            transfer_fallback = self.transfer_fallback

        tts_fallback_model_ids: list[str] | Unset = UNSET
        if not isinstance(self.tts_fallback_model_ids, Unset):
            tts_fallback_model_ids = self.tts_fallback_model_ids

        tts_model_id: str | Unset = UNSET
        if not isinstance(self.tts_model_id, Unset):
            tts_model_id = str(self.tts_model_id)

        tts_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tts_params, Unset):
            tts_params = self.tts_params.to_dict()

        tts_voice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tts_voice, Unset):
            tts_voice = self.tts_voice.to_dict()

        tts_voice_id: str | Unset = UNSET
        if not isinstance(self.tts_voice_id, Unset):
            tts_voice_id = str(self.tts_voice_id)

        turn_preset: str | Unset = UNSET
        if not isinstance(self.turn_preset, Unset):
            turn_preset = self.turn_preset

        turn_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.turn_profile, Unset):
            turn_profile = self.turn_profile.to_dict()

        vocabulary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vocabulary, Unset):
            vocabulary = self.vocabulary.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assistant_id": assistant_id,
                "created_at": created_at,
                "created_by": created_by,
                "greeting_text": greeting_text,
                "id": id,
                "language": language,
                "mode": mode,
                "system_prompt": system_prompt,
                "version": version,
            }
        )
        if agent_type is not UNSET:
            field_dict["agent_type"] = agent_type
        if call_handling is not UNSET:
            field_dict["call_handling"] = call_handling
        if denoise is not UNSET:
            field_dict["denoise"] = denoise
        if disclosure is not UNSET:
            field_dict["disclosure"] = disclosure
        if fillers is not UNSET:
            field_dict["fillers"] = fillers
        if flow is not UNSET:
            field_dict["flow"] = flow
        if greeting_audio is not UNSET:
            field_dict["greeting_audio"] = greeting_audio
        if guardrails is not UNSET:
            field_dict["guardrails"] = guardrails
        if interruption_profile is not UNSET:
            field_dict["interruption_profile"] = interruption_profile
        if knowledge_base_ids is not UNSET:
            field_dict["knowledge_base_ids"] = knowledge_base_ids
        if language_voices is not UNSET:
            field_dict["language_voices"] = language_voices
        if languages_extra is not UNSET:
            field_dict["languages_extra"] = languages_extra
        if latency is not UNSET:
            field_dict["latency"] = latency
        if llm_fallback_model_ids is not UNSET:
            field_dict["llm_fallback_model_ids"] = llm_fallback_model_ids
        if llm_model_id is not UNSET:
            field_dict["llm_model_id"] = llm_model_id
        if llm_params is not UNSET:
            field_dict["llm_params"] = llm_params
        if max_call_seconds is not UNSET:
            field_dict["max_call_seconds"] = max_call_seconds
        if natural_speech is not UNSET:
            field_dict["natural_speech"] = natural_speech
        if post_call is not UNSET:
            field_dict["post_call"] = post_call
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if s2s_fallback_model_ids is not UNSET:
            field_dict["s2s_fallback_model_ids"] = s2s_fallback_model_ids
        if s2s_model_id is not UNSET:
            field_dict["s2s_model_id"] = s2s_model_id
        if s2s_params is not UNSET:
            field_dict["s2s_params"] = s2s_params
        if stt_fallback_model_ids is not UNSET:
            field_dict["stt_fallback_model_ids"] = stt_fallback_model_ids
        if stt_model_id is not UNSET:
            field_dict["stt_model_id"] = stt_model_id
        if stt_params is not UNSET:
            field_dict["stt_params"] = stt_params
        if tools is not UNSET:
            field_dict["tools"] = tools
        if transfer_fallback is not UNSET:
            field_dict["transfer_fallback"] = transfer_fallback
        if tts_fallback_model_ids is not UNSET:
            field_dict["tts_fallback_model_ids"] = tts_fallback_model_ids
        if tts_model_id is not UNSET:
            field_dict["tts_model_id"] = tts_model_id
        if tts_params is not UNSET:
            field_dict["tts_params"] = tts_params
        if tts_voice is not UNSET:
            field_dict["tts_voice"] = tts_voice
        if tts_voice_id is not UNSET:
            field_dict["tts_voice_id"] = tts_voice_id
        if turn_preset is not UNSET:
            field_dict["turn_preset"] = turn_preset
        if turn_profile is not UNSET:
            field_dict["turn_profile"] = turn_profile
        if vocabulary is not UNSET:
            field_dict["vocabulary"] = vocabulary

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.assistant_tool import AssistantTool
        from ..models.assistant_version_language_voices import (
            AssistantVersionLanguageVoices,
        )
        from ..models.assistant_version_llm_params import AssistantVersionLlmParams
        from ..models.assistant_version_s2s_params import AssistantVersionS2SParams
        from ..models.assistant_version_stt_params import AssistantVersionSttParams
        from ..models.assistant_version_tts_params import AssistantVersionTtsParams
        from ..models.call_handling import CallHandling
        from ..models.disclosure_spec import DisclosureSpec
        from ..models.flow_spec import FlowSpec
        from ..models.greeting_audio import GreetingAudio
        from ..models.guardrails_spec import GuardrailsSpec
        from ..models.interruption_profile import InterruptionProfile
        from ..models.latency_settings import LatencySettings
        from ..models.natural_speech import NaturalSpeech
        from ..models.post_call_settings import PostCallSettings
        from ..models.turn_profile import TurnProfile
        from ..models.vocabulary import Vocabulary
        from ..models.voice_ref import VoiceRef

        d = dict(src_dict)
        assistant_id = UUID(d.pop("assistant_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = d.pop("created_by")

        greeting_text = d.pop("greeting_text")

        id = UUID(d.pop("id"))

        language = d.pop("language")

        mode = check_assistant_version_mode(d.pop("mode"))

        system_prompt = d.pop("system_prompt")

        version = d.pop("version")

        _agent_type = d.pop("agent_type", UNSET)
        agent_type: AssistantVersionAgentType | Unset
        if isinstance(_agent_type, Unset):
            agent_type = UNSET
        else:
            agent_type = check_assistant_version_agent_type(_agent_type)

        _call_handling = d.pop("call_handling", UNSET)
        call_handling: CallHandling | Unset
        if isinstance(_call_handling, Unset):
            call_handling = UNSET
        else:
            call_handling = CallHandling.from_dict(_call_handling)

        denoise = d.pop("denoise", UNSET)

        _disclosure = d.pop("disclosure", UNSET)
        disclosure: DisclosureSpec | Unset
        if isinstance(_disclosure, Unset):
            disclosure = UNSET
        else:
            disclosure = DisclosureSpec.from_dict(_disclosure)

        fillers = cast(list[str], d.pop("fillers", UNSET))

        _flow = d.pop("flow", UNSET)
        flow: FlowSpec | Unset
        if isinstance(_flow, Unset):
            flow = UNSET
        else:
            flow = FlowSpec.from_dict(_flow)

        _greeting_audio = d.pop("greeting_audio", UNSET)
        greeting_audio: GreetingAudio | Unset
        if isinstance(_greeting_audio, Unset):
            greeting_audio = UNSET
        else:
            greeting_audio = GreetingAudio.from_dict(_greeting_audio)

        _guardrails = d.pop("guardrails", UNSET)
        guardrails: GuardrailsSpec | Unset
        if isinstance(_guardrails, Unset):
            guardrails = UNSET
        else:
            guardrails = GuardrailsSpec.from_dict(_guardrails)

        _interruption_profile = d.pop("interruption_profile", UNSET)
        interruption_profile: InterruptionProfile | Unset
        if isinstance(_interruption_profile, Unset):
            interruption_profile = UNSET
        else:
            interruption_profile = InterruptionProfile.from_dict(_interruption_profile)

        knowledge_base_ids = cast(list[str], d.pop("knowledge_base_ids", UNSET))

        _language_voices = d.pop("language_voices", UNSET)
        language_voices: AssistantVersionLanguageVoices | Unset
        if isinstance(_language_voices, Unset):
            language_voices = UNSET
        else:
            language_voices = AssistantVersionLanguageVoices.from_dict(_language_voices)

        languages_extra = cast(list[str], d.pop("languages_extra", UNSET))

        _latency = d.pop("latency", UNSET)
        latency: LatencySettings | Unset
        if isinstance(_latency, Unset):
            latency = UNSET
        else:
            latency = LatencySettings.from_dict(_latency)

        llm_fallback_model_ids = cast(list[str], d.pop("llm_fallback_model_ids", UNSET))

        _llm_model_id = d.pop("llm_model_id", UNSET)
        llm_model_id: UUID | Unset
        if isinstance(_llm_model_id, Unset):
            llm_model_id = UNSET
        else:
            llm_model_id = UUID(_llm_model_id)

        _llm_params = d.pop("llm_params", UNSET)
        llm_params: AssistantVersionLlmParams | Unset
        if isinstance(_llm_params, Unset):
            llm_params = UNSET
        else:
            llm_params = AssistantVersionLlmParams.from_dict(_llm_params)

        max_call_seconds = d.pop("max_call_seconds", UNSET)

        _natural_speech = d.pop("natural_speech", UNSET)
        natural_speech: NaturalSpeech | Unset
        if isinstance(_natural_speech, Unset):
            natural_speech = UNSET
        else:
            natural_speech = NaturalSpeech.from_dict(_natural_speech)

        _post_call = d.pop("post_call", UNSET)
        post_call: PostCallSettings | Unset
        if isinstance(_post_call, Unset):
            post_call = UNSET
        else:
            post_call = PostCallSettings.from_dict(_post_call)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = datetime.datetime.fromisoformat(_published_at)

        s2s_fallback_model_ids = cast(list[str], d.pop("s2s_fallback_model_ids", UNSET))

        _s2s_model_id = d.pop("s2s_model_id", UNSET)
        s2s_model_id: UUID | Unset
        if isinstance(_s2s_model_id, Unset):
            s2s_model_id = UNSET
        else:
            s2s_model_id = UUID(_s2s_model_id)

        _s2s_params = d.pop("s2s_params", UNSET)
        s2s_params: AssistantVersionS2SParams | Unset
        if isinstance(_s2s_params, Unset):
            s2s_params = UNSET
        else:
            s2s_params = AssistantVersionS2SParams.from_dict(_s2s_params)

        stt_fallback_model_ids = cast(list[str], d.pop("stt_fallback_model_ids", UNSET))

        _stt_model_id = d.pop("stt_model_id", UNSET)
        stt_model_id: UUID | Unset
        if isinstance(_stt_model_id, Unset):
            stt_model_id = UNSET
        else:
            stt_model_id = UUID(_stt_model_id)

        _stt_params = d.pop("stt_params", UNSET)
        stt_params: AssistantVersionSttParams | Unset
        if isinstance(_stt_params, Unset):
            stt_params = UNSET
        else:
            stt_params = AssistantVersionSttParams.from_dict(_stt_params)

        _tools = d.pop("tools", UNSET)
        tools: list[AssistantTool] | Unset = UNSET
        if _tools is not UNSET:
            tools = []
            for tools_item_data in _tools:
                tools_item = AssistantTool.from_dict(tools_item_data)

                tools.append(tools_item)

        _transfer_fallback = d.pop("transfer_fallback", UNSET)
        transfer_fallback: AssistantVersionTransferFallback | Unset
        if isinstance(_transfer_fallback, Unset):
            transfer_fallback = UNSET
        else:
            transfer_fallback = check_assistant_version_transfer_fallback(
                _transfer_fallback
            )

        tts_fallback_model_ids = cast(list[str], d.pop("tts_fallback_model_ids", UNSET))

        _tts_model_id = d.pop("tts_model_id", UNSET)
        tts_model_id: UUID | Unset
        if isinstance(_tts_model_id, Unset):
            tts_model_id = UNSET
        else:
            tts_model_id = UUID(_tts_model_id)

        _tts_params = d.pop("tts_params", UNSET)
        tts_params: AssistantVersionTtsParams | Unset
        if isinstance(_tts_params, Unset):
            tts_params = UNSET
        else:
            tts_params = AssistantVersionTtsParams.from_dict(_tts_params)

        _tts_voice = d.pop("tts_voice", UNSET)
        tts_voice: VoiceRef | Unset
        if isinstance(_tts_voice, Unset):
            tts_voice = UNSET
        else:
            tts_voice = VoiceRef.from_dict(_tts_voice)

        _tts_voice_id = d.pop("tts_voice_id", UNSET)
        tts_voice_id: UUID | Unset
        if isinstance(_tts_voice_id, Unset):
            tts_voice_id = UNSET
        else:
            tts_voice_id = UUID(_tts_voice_id)

        _turn_preset = d.pop("turn_preset", UNSET)
        turn_preset: AssistantVersionTurnPreset | Unset
        if isinstance(_turn_preset, Unset):
            turn_preset = UNSET
        else:
            turn_preset = check_assistant_version_turn_preset(_turn_preset)

        _turn_profile = d.pop("turn_profile", UNSET)
        turn_profile: TurnProfile | Unset
        if isinstance(_turn_profile, Unset):
            turn_profile = UNSET
        else:
            turn_profile = TurnProfile.from_dict(_turn_profile)

        _vocabulary = d.pop("vocabulary", UNSET)
        vocabulary: Vocabulary | Unset
        if isinstance(_vocabulary, Unset):
            vocabulary = UNSET
        else:
            vocabulary = Vocabulary.from_dict(_vocabulary)

        assistant_version = cls(
            assistant_id=assistant_id,
            created_at=created_at,
            created_by=created_by,
            greeting_text=greeting_text,
            id=id,
            language=language,
            mode=mode,
            system_prompt=system_prompt,
            version=version,
            agent_type=agent_type,
            call_handling=call_handling,
            denoise=denoise,
            disclosure=disclosure,
            fillers=fillers,
            flow=flow,
            greeting_audio=greeting_audio,
            guardrails=guardrails,
            interruption_profile=interruption_profile,
            knowledge_base_ids=knowledge_base_ids,
            language_voices=language_voices,
            languages_extra=languages_extra,
            latency=latency,
            llm_fallback_model_ids=llm_fallback_model_ids,
            llm_model_id=llm_model_id,
            llm_params=llm_params,
            max_call_seconds=max_call_seconds,
            natural_speech=natural_speech,
            post_call=post_call,
            published_at=published_at,
            s2s_fallback_model_ids=s2s_fallback_model_ids,
            s2s_model_id=s2s_model_id,
            s2s_params=s2s_params,
            stt_fallback_model_ids=stt_fallback_model_ids,
            stt_model_id=stt_model_id,
            stt_params=stt_params,
            tools=tools,
            transfer_fallback=transfer_fallback,
            tts_fallback_model_ids=tts_fallback_model_ids,
            tts_model_id=tts_model_id,
            tts_params=tts_params,
            tts_voice=tts_voice,
            tts_voice_id=tts_voice_id,
            turn_preset=turn_preset,
            turn_profile=turn_profile,
            vocabulary=vocabulary,
        )

        return assistant_version
