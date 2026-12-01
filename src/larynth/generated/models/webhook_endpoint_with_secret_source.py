from typing import Literal

WebhookEndpointWithSecretSource = Literal["make", "n8n", "zapier"]

WEBHOOK_ENDPOINT_WITH_SECRET_SOURCE_VALUES: set[WebhookEndpointWithSecretSource] = {
    "make",
    "n8n",
    "zapier",
}


def check_webhook_endpoint_with_secret_source(
    value: str,
) -> WebhookEndpointWithSecretSource:
    if value in WEBHOOK_ENDPOINT_WITH_SECRET_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_ENDPOINT_WITH_SECRET_SOURCE_VALUES!r}"
    )
