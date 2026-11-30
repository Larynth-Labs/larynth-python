from typing import Literal

WebhookEndpointSource = Literal["make", "n8n", "zapier"]

WEBHOOK_ENDPOINT_SOURCE_VALUES: set[WebhookEndpointSource] = {
    "make",
    "n8n",
    "zapier",
}


def check_webhook_endpoint_source(value: str) -> WebhookEndpointSource:
    if value in WEBHOOK_ENDPOINT_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_ENDPOINT_SOURCE_VALUES!r}"
    )
