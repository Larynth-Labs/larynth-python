from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.call_handling_ambient_level import (
    CallHandlingAmbientLevel,
    check_call_handling_ambient_level,
)
from ..models.call_handling_claim_guard import (
    CallHandlingClaimGuard,
    check_call_handling_claim_guard,
)
from ..models.call_handling_dtmf_end_key import (
    CallHandlingDtmfEndKey,
    check_call_handling_dtmf_end_key,
)
from ..models.call_handling_idle_reminder_after_s import (
    CallHandlingIdleReminderAfterS,
    check_call_handling_idle_reminder_after_s,
)
from ..models.call_handling_interruptions import (
    CallHandlingInterruptions,
    check_call_handling_interruptions,
)
from ..models.call_handling_max_reply import (
    CallHandlingMaxReply,
    check_call_handling_max_reply,
)
from ..models.call_handling_silence_end_s import (
    CallHandlingSilenceEndS,
    check_call_handling_silence_end_s,
)
from ..models.call_handling_voicemail_action import (
    CallHandlingVoicemailAction,
    check_call_handling_voicemail_action,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.human_route import HumanRoute


T = TypeVar("T", bound="CallHandling")


@_attrs_define
class CallHandling:
    """
    Attributes:
        ambient_level (CallHandlingAmbientLevel | Unset): How loud the background sound is. Unset is medium
        ambient_sound (str | Unset): Low background sound the caller hears; never recorded. A key from GET
            /v1/catalog/ambient-sounds. Unset is off
        claim_guard (CallHandlingClaimGuard | Unset): What happens when the agent says it booked, cancelled, saved, sent
            or transferred something no successful tool result backs. count only counts it, rewrite also swaps the reply for
            a safe line. Unset is count
        dtmf_end_key (CallHandlingDtmfEndKey | Unset): Key that ends a keypad entry. Unset is #
        dtmf_input (bool | Unset): Keypad entries reach the agent as caller input; digits are masked in transcripts.
            Unset is on. On outbound calls a lone 9 always opts the caller out
        dtmf_max_digits (int | Unset): An entry also ends at this many digits; 0 is no limit
        dtmf_wait_ms (int | Unset): An entry also ends this long after the last key. Unset is 3000
        end_on_goodbye (bool | Unset):
        human_route (HumanRoute | Unset):
        idle_reminder (bool | Unset): Ask whether the caller is still there before the silence hang-up. Unset is on
        idle_reminder_after_s (CallHandlingIdleReminderAfterS | Unset): Seconds of caller silence before each check-in.
            Unset is half of silence_end_s. idle_reminder_after_s times idle_reminder_count must be less than silence_end_s
        idle_reminder_count (int | Unset): How many times the agent checks in while the caller stays silent. Unset is 1
        idle_reminder_text (str | Unset): What the agent says to check in, 1 to 200 characters after trimming, in the
            main language. Unset uses the built-in line; extra languages always use their built-in lines
        interruptions (CallHandlingInterruptions | Unset): How easily the caller can interrupt the agent while it talks;
            off lets the agent finish and answers the caller after. Ignored when turn_preset is custom. Unset is normal
        ivr_goal (str | Unset): What the agent tries to reach in a phone menu, for example billing
        ivr_navigation (bool | Unset): Navigate phone menus on outbound calls, with at most 2 minutes in menus and 3
            minutes on hold; the call ends as no_resolution with label phone_menu when the menu cannot be passed. Unset is
            off
        listener_words (list[str] | Unset): Words the agent keeps talking through, such as uh-huh or yeah; each 1 to 40
            characters after trimming, matched without case and de-duplicated. Unset uses default_listener_words from
            listTurnPresets for the agent language; an empty list turns the list off. Overrides
            interruption_profile.ignore_words unless turn_preset is custom
        max_reply (CallHandlingMaxReply | Unset):
        message_read_back (bool | Unset): When the agent takes a message, it reads the name, callback number and message
            back before closing and fixes anything the caller corrects. Unset is off
        recording (bool | Unset): Record calls of this agent. Unset is on; off still keeps transcripts and the caller
            hears that the call may be transcribed
        silence_end_s (CallHandlingSilenceEndS | Unset): End the call after this much caller silence. Unset is 30
        voicemail_action (CallHandlingVoicemailAction | Unset): What the agent does on voicemail. Unset follows the
            platform suggestion: hang_up until number reputation is cleared, then leave_message
        voicemail_detection (bool | Unset): Detect voicemail and phone menus on outbound calls. Unset is on; a campaign
            or createCall amd_mode overrides it
        voicemail_message (str | Unset): The purpose part of the voicemail; it is played after the opening line (or the
            business identification with the AI disclosure) and before the callback number, and telemarketing adds the opt-
            out line when that calling rule is on
    """

    ambient_level: CallHandlingAmbientLevel | Unset = UNSET
    ambient_sound: str | Unset = UNSET
    claim_guard: CallHandlingClaimGuard | Unset = UNSET
    dtmf_end_key: CallHandlingDtmfEndKey | Unset = UNSET
    dtmf_input: bool | Unset = UNSET
    dtmf_max_digits: int | Unset = UNSET
    dtmf_wait_ms: int | Unset = UNSET
    end_on_goodbye: bool | Unset = UNSET
    human_route: HumanRoute | Unset = UNSET
    idle_reminder: bool | Unset = UNSET
    idle_reminder_after_s: CallHandlingIdleReminderAfterS | Unset = UNSET
    idle_reminder_count: int | Unset = UNSET
    idle_reminder_text: str | Unset = UNSET
    interruptions: CallHandlingInterruptions | Unset = UNSET
    ivr_goal: str | Unset = UNSET
    ivr_navigation: bool | Unset = UNSET
    listener_words: list[str] | Unset = UNSET
    max_reply: CallHandlingMaxReply | Unset = UNSET
    message_read_back: bool | Unset = UNSET
    recording: bool | Unset = UNSET
    silence_end_s: CallHandlingSilenceEndS | Unset = UNSET
    voicemail_action: CallHandlingVoicemailAction | Unset = UNSET
    voicemail_detection: bool | Unset = UNSET
    voicemail_message: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ambient_level: str | Unset = UNSET
        if not isinstance(self.ambient_level, Unset):
            ambient_level = self.ambient_level

        ambient_sound = self.ambient_sound

        claim_guard: str | Unset = UNSET
        if not isinstance(self.claim_guard, Unset):
            claim_guard = self.claim_guard

        dtmf_end_key: str | Unset = UNSET
        if not isinstance(self.dtmf_end_key, Unset):
            dtmf_end_key = self.dtmf_end_key

        dtmf_input = self.dtmf_input

        dtmf_max_digits = self.dtmf_max_digits

        dtmf_wait_ms = self.dtmf_wait_ms

        end_on_goodbye = self.end_on_goodbye

        human_route: dict[str, Any] | Unset = UNSET
        if not isinstance(self.human_route, Unset):
            human_route = self.human_route.to_dict()

        idle_reminder = self.idle_reminder

        idle_reminder_after_s: int | Unset = UNSET
        if not isinstance(self.idle_reminder_after_s, Unset):
            idle_reminder_after_s = self.idle_reminder_after_s

        idle_reminder_count = self.idle_reminder_count

        idle_reminder_text = self.idle_reminder_text

        interruptions: str | Unset = UNSET
        if not isinstance(self.interruptions, Unset):
            interruptions = self.interruptions

        ivr_goal = self.ivr_goal

        ivr_navigation = self.ivr_navigation

        listener_words: list[str] | Unset = UNSET
        if not isinstance(self.listener_words, Unset):
            listener_words = self.listener_words

        max_reply: str | Unset = UNSET
        if not isinstance(self.max_reply, Unset):
            max_reply = self.max_reply

        message_read_back = self.message_read_back

        recording = self.recording

        silence_end_s: int | Unset = UNSET
        if not isinstance(self.silence_end_s, Unset):
            silence_end_s = self.silence_end_s

        voicemail_action: str | Unset = UNSET
        if not isinstance(self.voicemail_action, Unset):
            voicemail_action = self.voicemail_action

        voicemail_detection = self.voicemail_detection

        voicemail_message = self.voicemail_message

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ambient_level is not UNSET:
            field_dict["ambient_level"] = ambient_level
        if ambient_sound is not UNSET:
            field_dict["ambient_sound"] = ambient_sound
        if claim_guard is not UNSET:
            field_dict["claim_guard"] = claim_guard
        if dtmf_end_key is not UNSET:
            field_dict["dtmf_end_key"] = dtmf_end_key
        if dtmf_input is not UNSET:
            field_dict["dtmf_input"] = dtmf_input
        if dtmf_max_digits is not UNSET:
            field_dict["dtmf_max_digits"] = dtmf_max_digits
        if dtmf_wait_ms is not UNSET:
            field_dict["dtmf_wait_ms"] = dtmf_wait_ms
        if end_on_goodbye is not UNSET:
            field_dict["end_on_goodbye"] = end_on_goodbye
        if human_route is not UNSET:
            field_dict["human_route"] = human_route
        if idle_reminder is not UNSET:
            field_dict["idle_reminder"] = idle_reminder
        if idle_reminder_after_s is not UNSET:
            field_dict["idle_reminder_after_s"] = idle_reminder_after_s
        if idle_reminder_count is not UNSET:
            field_dict["idle_reminder_count"] = idle_reminder_count
        if idle_reminder_text is not UNSET:
            field_dict["idle_reminder_text"] = idle_reminder_text
        if interruptions is not UNSET:
            field_dict["interruptions"] = interruptions
        if ivr_goal is not UNSET:
            field_dict["ivr_goal"] = ivr_goal
        if ivr_navigation is not UNSET:
            field_dict["ivr_navigation"] = ivr_navigation
        if listener_words is not UNSET:
            field_dict["listener_words"] = listener_words
        if max_reply is not UNSET:
            field_dict["max_reply"] = max_reply
        if message_read_back is not UNSET:
            field_dict["message_read_back"] = message_read_back
        if recording is not UNSET:
            field_dict["recording"] = recording
        if silence_end_s is not UNSET:
            field_dict["silence_end_s"] = silence_end_s
        if voicemail_action is not UNSET:
            field_dict["voicemail_action"] = voicemail_action
        if voicemail_detection is not UNSET:
            field_dict["voicemail_detection"] = voicemail_detection
        if voicemail_message is not UNSET:
            field_dict["voicemail_message"] = voicemail_message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.human_route import HumanRoute

        d = dict(src_dict)
        _ambient_level = d.pop("ambient_level", UNSET)
        ambient_level: CallHandlingAmbientLevel | Unset
        if isinstance(_ambient_level, Unset):
            ambient_level = UNSET
        else:
            ambient_level = check_call_handling_ambient_level(_ambient_level)

        ambient_sound = d.pop("ambient_sound", UNSET)

        _claim_guard = d.pop("claim_guard", UNSET)
        claim_guard: CallHandlingClaimGuard | Unset
        if isinstance(_claim_guard, Unset):
            claim_guard = UNSET
        else:
            claim_guard = check_call_handling_claim_guard(_claim_guard)

        _dtmf_end_key = d.pop("dtmf_end_key", UNSET)
        dtmf_end_key: CallHandlingDtmfEndKey | Unset
        if isinstance(_dtmf_end_key, Unset):
            dtmf_end_key = UNSET
        else:
            dtmf_end_key = check_call_handling_dtmf_end_key(_dtmf_end_key)

        dtmf_input = d.pop("dtmf_input", UNSET)

        dtmf_max_digits = d.pop("dtmf_max_digits", UNSET)

        dtmf_wait_ms = d.pop("dtmf_wait_ms", UNSET)

        end_on_goodbye = d.pop("end_on_goodbye", UNSET)

        _human_route = d.pop("human_route", UNSET)
        human_route: HumanRoute | Unset
        if isinstance(_human_route, Unset):
            human_route = UNSET
        else:
            human_route = HumanRoute.from_dict(_human_route)

        idle_reminder = d.pop("idle_reminder", UNSET)

        _idle_reminder_after_s = d.pop("idle_reminder_after_s", UNSET)
        idle_reminder_after_s: CallHandlingIdleReminderAfterS | Unset
        if isinstance(_idle_reminder_after_s, Unset):
            idle_reminder_after_s = UNSET
        else:
            idle_reminder_after_s = check_call_handling_idle_reminder_after_s(
                _idle_reminder_after_s
            )

        idle_reminder_count = d.pop("idle_reminder_count", UNSET)

        idle_reminder_text = d.pop("idle_reminder_text", UNSET)

        _interruptions = d.pop("interruptions", UNSET)
        interruptions: CallHandlingInterruptions | Unset
        if isinstance(_interruptions, Unset):
            interruptions = UNSET
        else:
            interruptions = check_call_handling_interruptions(_interruptions)

        ivr_goal = d.pop("ivr_goal", UNSET)

        ivr_navigation = d.pop("ivr_navigation", UNSET)

        listener_words = cast(list[str], d.pop("listener_words", UNSET))

        _max_reply = d.pop("max_reply", UNSET)
        max_reply: CallHandlingMaxReply | Unset
        if isinstance(_max_reply, Unset):
            max_reply = UNSET
        else:
            max_reply = check_call_handling_max_reply(_max_reply)

        message_read_back = d.pop("message_read_back", UNSET)

        recording = d.pop("recording", UNSET)

        _silence_end_s = d.pop("silence_end_s", UNSET)
        silence_end_s: CallHandlingSilenceEndS | Unset
        if isinstance(_silence_end_s, Unset):
            silence_end_s = UNSET
        else:
            silence_end_s = check_call_handling_silence_end_s(_silence_end_s)

        _voicemail_action = d.pop("voicemail_action", UNSET)
        voicemail_action: CallHandlingVoicemailAction | Unset
        if isinstance(_voicemail_action, Unset):
            voicemail_action = UNSET
        else:
            voicemail_action = check_call_handling_voicemail_action(_voicemail_action)

        voicemail_detection = d.pop("voicemail_detection", UNSET)

        voicemail_message = d.pop("voicemail_message", UNSET)

        call_handling = cls(
            ambient_level=ambient_level,
            ambient_sound=ambient_sound,
            claim_guard=claim_guard,
            dtmf_end_key=dtmf_end_key,
            dtmf_input=dtmf_input,
            dtmf_max_digits=dtmf_max_digits,
            dtmf_wait_ms=dtmf_wait_ms,
            end_on_goodbye=end_on_goodbye,
            human_route=human_route,
            idle_reminder=idle_reminder,
            idle_reminder_after_s=idle_reminder_after_s,
            idle_reminder_count=idle_reminder_count,
            idle_reminder_text=idle_reminder_text,
            interruptions=interruptions,
            ivr_goal=ivr_goal,
            ivr_navigation=ivr_navigation,
            listener_words=listener_words,
            max_reply=max_reply,
            message_read_back=message_read_back,
            recording=recording,
            silence_end_s=silence_end_s,
            voicemail_action=voicemail_action,
            voicemail_detection=voicemail_detection,
            voicemail_message=voicemail_message,
        )

        return call_handling
