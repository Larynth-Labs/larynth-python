from typing import Literal

NaturalSpeechLevel = Literal["light", "medium", "off"]

NATURAL_SPEECH_LEVEL_VALUES: set[NaturalSpeechLevel] = {
    "light",
    "medium",
    "off",
}


def check_natural_speech_level(value: str) -> NaturalSpeechLevel:
    if value in NATURAL_SPEECH_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {NATURAL_SPEECH_LEVEL_VALUES!r}"
    )
