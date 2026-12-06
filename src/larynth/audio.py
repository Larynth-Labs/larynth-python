from dataclasses import dataclass
from uuid import UUID

import httpx

from .generated import errors
from .generated.api.assistants import get_greeting_audio as _greeting
from .generated.api.recordings import get_call_recording_audio as _call_recording
from .generated.api.recordings import get_recording_audio as _recording
from .generated.client import AuthenticatedClient
from .generated.types import UNSET, Unset


@dataclass(frozen=True)
class Audio:
    content: bytes
    content_type: str
    status_code: int
    content_range: str | None = None


def _audio(response: httpx.Response) -> Audio:
    if response.status_code not in (200, 206):
        raise errors.UnexpectedStatus(response.status_code, response.content)
    return Audio(
        content=response.content,
        content_type=response.headers.get("content-type", "audio/wav"),
        status_code=response.status_code,
        content_range=response.headers.get("content-range"),
    )


def get_greeting_audio(id: UUID, v: int, *, client: AuthenticatedClient) -> Audio:
    return _audio(client.get_httpx_client().request(**_greeting._get_kwargs(id=id, v=v)))


async def get_greeting_audio_async(id: UUID, v: int, *, client: AuthenticatedClient) -> Audio:
    return _audio(await client.get_async_httpx_client().request(**_greeting._get_kwargs(id=id, v=v)))


def get_call_recording_audio(call_id: str, *, client: AuthenticatedClient, range_: str | Unset = UNSET) -> Audio:
    return _audio(client.get_httpx_client().request(**_call_recording._get_kwargs(call_id=call_id, range_=range_)))


async def get_call_recording_audio_async(
    call_id: str, *, client: AuthenticatedClient, range_: str | Unset = UNSET
) -> Audio:
    return _audio(
        await client.get_async_httpx_client().request(**_call_recording._get_kwargs(call_id=call_id, range_=range_))
    )


def get_recording_audio(id: UUID, *, client: AuthenticatedClient, range_: str | Unset = UNSET) -> Audio:
    return _audio(client.get_httpx_client().request(**_recording._get_kwargs(id=id, range_=range_)))


async def get_recording_audio_async(id: UUID, *, client: AuthenticatedClient, range_: str | Unset = UNSET) -> Audio:
    return _audio(await client.get_async_httpx_client().request(**_recording._get_kwargs(id=id, range_=range_)))
