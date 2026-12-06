from .audio import (
    Audio,
    get_call_recording_audio,
    get_call_recording_audio_async,
    get_greeting_audio,
    get_greeting_audio_async,
    get_recording_audio,
    get_recording_audio_async,
)
from .generated import AuthenticatedClient, Client
from .webhooks import (
    DEFAULT_TOLERANCE_SECONDS,
    SECRET_PREFIX,
    WebhookVerificationError,
    sign,
    verify,
)

__all__ = [
    "DEFAULT_TOLERANCE_SECONDS",
    "SECRET_PREFIX",
    "Audio",
    "AuthenticatedClient",
    "Client",
    "WebhookVerificationError",
    "authenticated_client",
    "get_call_recording_audio",
    "get_call_recording_audio_async",
    "get_greeting_audio",
    "get_greeting_audio_async",
    "get_recording_audio",
    "get_recording_audio_async",
    "sign",
    "verify",
]


def authenticated_client(api_key: str, base_url: str) -> AuthenticatedClient:
    return AuthenticatedClient(base_url=base_url, token=api_key, raise_on_unexpected_status=True)
