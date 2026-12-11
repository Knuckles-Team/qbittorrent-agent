# CONN-QBITTORRENT-AGENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-QBITTORRENT-AGENT-R001` | `tests/test_session_relogin.py::test_expired_session_logs_in_again_and_retries_once` | `tests/test_session_relogin.py::test_expired_session_logs_in_again_and_retries_once` and `::test_second_consecutive_rejection_raises_without_looping` must pass. |
| T-002 | `CONN-QBITTORRENT-AGENT-R002` | `tests/test_session_relogin.py::test_post_also_retries_on_401` | `tests/test_session_relogin.py::test_post_also_retries_on_401` must observe the retry through `_post`. |
| T-003 | `CONN-QBITTORRENT-AGENT-R003` | `tests/test_session_relogin.py::test_public_operation_recovers_from_expired_session` | `tests/test_session_relogin.py::test_public_operation_recovers_from_expired_session` must call `app_version` against a faked transport. |
| T-004 | `CONN-QBITTORRENT-AGENT-R004` | `tests/test_fleet_name.py::test_connector_name_is_the_fleet_name` | Every connector name in the package is `qbittorrent-mcp`. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-QBITTORRENT-AGENT-R005`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-QBITTORRENT-AGENT-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-QBITTORRENT-AGENT-R005` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
