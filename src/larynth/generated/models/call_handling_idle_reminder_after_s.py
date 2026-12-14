from typing import Literal

CallHandlingIdleReminderAfterS = Literal[5, 10, 15, 20, 30]

CALL_HANDLING_IDLE_REMINDER_AFTER_S_VALUES: set[CallHandlingIdleReminderAfterS] = {
    5,
    10,
    15,
    20,
    30,
}


def check_call_handling_idle_reminder_after_s(
    value: int,
) -> CallHandlingIdleReminderAfterS:
    if value in CALL_HANDLING_IDLE_REMINDER_AFTER_S_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CALL_HANDLING_IDLE_REMINDER_AFTER_S_VALUES!r}"
    )
