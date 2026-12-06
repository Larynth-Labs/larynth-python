from uuid import UUID

import httpx
import pytest

from larynth import (
    Audio,
    authenticated_client,
    get_call_recording_audio,
    get_greeting_audio,
    get_recording_audio,
)
from larynth.generated.errors import UnexpectedStatus

WAV = b"RIFF\x00\x00\x00\x00WAVE"
ID = UUID("0b1c2d3e-4f50-6172-8394-a5b6c7d8e9f0")


def client_for(handler):
    client = authenticated_client("lx_test", "https://api.example.com")
    client.set_httpx_client(httpx.Client(base_url="https://api.example.com", transport=httpx.MockTransport(handler)))
    return client


def test_greeting_audio_returns_bytes_and_content_type():
    seen = {}

    def handler(request):
        seen["path"] = request.url.path
        return httpx.Response(200, content=WAV, headers={"content-type": "audio/wav"})

    audio = get_greeting_audio(ID, 3, client=client_for(handler))
    assert audio == Audio(content=WAV, content_type="audio/wav", status_code=200)
    assert seen["path"] == f"/v1/assistants/{ID}/versions/3/greeting-audio"


def test_call_recording_audio_supports_ranges():
    def handler(request):
        assert request.headers["range"] == "bytes=0-3"
        return httpx.Response(
            206,
            content=WAV[:4],
            headers={"content-type": "audio/wav", "content-range": "bytes 0-3/12"},
        )

    audio = get_call_recording_audio("us1_01J", client=client_for(handler), range_="bytes=0-3")
    assert audio.content == WAV[:4]
    assert audio.content_type == "audio/wav"
    assert audio.status_code == 206
    assert audio.content_range == "bytes 0-3/12"


def test_recording_audio_raises_on_error_status():
    def handler(request):
        return httpx.Response(404, json={"status": 404})

    with pytest.raises(UnexpectedStatus):
        get_recording_audio(ID, client=client_for(handler))
