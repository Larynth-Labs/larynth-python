from typing import Literal

WebhookMetadataSource = Literal["make", "n8n", "zapier"]

WEBHOOK_METADATA_SOURCE_VALUES: set[WebhookMetadataSource] = {
    "make",
    "n8n",
    "zapier",
}


def check_webhook_metadata_source(value: str) -> WebhookMetadataSource:
    if value in WEBHOOK_METADATA_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_METADATA_SOURCE_VALUES!r}"
    )
