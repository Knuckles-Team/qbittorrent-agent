# CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every listed operation is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2`: `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned; the regenerating change adds the test): every served binding's `(verb, path)` pair matches the pinned qBittorrent WebAPI routes for its operation, and a second generation pass is byte-identical to the committed surface.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1` | n/a: the generation validates the pinned routes before any surface change | n/a: the generation input is the pinned routes; a missing or unparsable source refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1` (regeneration is deterministic: same input source, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1` (a regeneration against new upstream routes re-points the pinned source and re-proves the row) |
| `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2` | n/a: the generation validates the pinned routes before any surface change | n/a: the generation input is the pinned routes; a missing or unparsable source refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2` (regeneration is deterministic: same input source, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2` (a regeneration against new upstream routes re-points the pinned source and re-proves the row) |
