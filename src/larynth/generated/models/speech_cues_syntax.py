from typing import Literal

SpeechCuesSyntax = Literal["angle", "none", "square"]

SPEECH_CUES_SYNTAX_VALUES: set[SpeechCuesSyntax] = {
    "angle",
    "none",
    "square",
}


def check_speech_cues_syntax(value: str) -> SpeechCuesSyntax:
    if value in SPEECH_CUES_SYNTAX_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SPEECH_CUES_SYNTAX_VALUES!r}"
    )
