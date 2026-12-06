# Changelog

All notable changes to this package are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Regenerated the client from the current public API spec.
- Audio endpoints return typed `Audio` results (bytes, content type, status and content range): `get_greeting_audio`, `get_call_recording_audio` and `get_recording_audio`, each with an `_async` variant. The generated functions for these operations return no audio and raise on a 200 when `raise_on_unexpected_status` is set.
- Regenerated the client from the current public API spec. It adds the alerts, analytics, issues, practice, call texts and knowledge-gap draft operations and the models that go with them.
- Webhook event types now include every event the API accepts.
- Breaking: the spam allow list is paginated; ListSpamAllow is now PageSpamAllow.
- Regenerated the client from the current public API spec. It adds the greeting audio operations (upload, remove and play a recorded greeting), the builder presets and price estimate catalog operations, and the models that go with them. Catalog models now carry `retires_on`, `latency_p95_ms`, `latency_samples`, `latency_source` and `latency_measured_at`, and `latency_basis` is `live` or `lab`.
- Regenerated the client from the current public API spec. It adds the call recording audio and peaks operations (`getCallRecordingAudio`, `getCallRecordingPeaks`), the ambient sounds catalog operation (`listCatalogAmbientSounds`), and the models that go with them. Call recordings now carry `lanes` and `started_offset_ms`, and call handling has an `ambient_level` of `low`, `medium` or `high`. Webhook event type groups add `bookings`, `issues`, `tools`, `knowledge` and `integrations`.
- Breaking: `ambient_sound` in call handling is now a string, a key from the ambient sounds catalog, instead of a fixed set of values.

## [0.1.0]

- Initial public release.
