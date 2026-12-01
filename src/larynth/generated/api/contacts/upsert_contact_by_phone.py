from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.upsert_contact_by_phone_request import UpsertContactByPhoneRequest
from ...models.upsert_contact_by_phone_result import UpsertContactByPhoneResult
from ...types import Response


def _get_kwargs(
    e164: str,
    *,
    body: UpsertContactByPhoneRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/contacts/by-phone/{e164}".format(
            e164=quote(str(e164), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Problem | UpsertContactByPhoneResult | None:
    if response.status_code == 200:
        response_200 = UpsertContactByPhoneResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Problem.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Problem.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Problem.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Problem.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Problem | UpsertContactByPhoneResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    e164: str,
    *,
    client: AuthenticatedClient,
    body: UpsertContactByPhoneRequest,
) -> Response[Problem | UpsertContactByPhoneResult]:
    """Create or update a contact by phone number; omitted fields are left as they are

    Args:
        e164 (str): E.164 number; the plus sign may be sent as %2B
        body (UpsertContactByPhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | UpsertContactByPhoneResult]
    """

    kwargs = _get_kwargs(
        e164=e164,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    e164: str,
    *,
    client: AuthenticatedClient,
    body: UpsertContactByPhoneRequest,
) -> Problem | UpsertContactByPhoneResult | None:
    """Create or update a contact by phone number; omitted fields are left as they are

    Args:
        e164 (str): E.164 number; the plus sign may be sent as %2B
        body (UpsertContactByPhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | UpsertContactByPhoneResult
    """

    return sync_detailed(
        e164=e164,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    e164: str,
    *,
    client: AuthenticatedClient,
    body: UpsertContactByPhoneRequest,
) -> Response[Problem | UpsertContactByPhoneResult]:
    """Create or update a contact by phone number; omitted fields are left as they are

    Args:
        e164 (str): E.164 number; the plus sign may be sent as %2B
        body (UpsertContactByPhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | UpsertContactByPhoneResult]
    """

    kwargs = _get_kwargs(
        e164=e164,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    e164: str,
    *,
    client: AuthenticatedClient,
    body: UpsertContactByPhoneRequest,
) -> Problem | UpsertContactByPhoneResult | None:
    """Create or update a contact by phone number; omitted fields are left as they are

    Args:
        e164 (str): E.164 number; the plus sign may be sent as %2B
        body (UpsertContactByPhoneRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | UpsertContactByPhoneResult
    """

    return (
        await asyncio_detailed(
            e164=e164,
            client=client,
            body=body,
        )
    ).parsed
