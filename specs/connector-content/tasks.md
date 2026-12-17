# CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R002 Pack extends only the core ontology.
- [ ] T003 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.1 Regenerate the client and the served surface from the pinned qBittorrent WebAPI routes so the 14 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T004 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R003.2 Regenerate the client and the served surface from the pinned qBittorrent WebAPI routes so the 4 method-mismatched bindings match the routes' methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [ ] T005 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R005 Download Client Steward agent.
- [ ] T007 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R006 Seeding Manager agent.
- [ ] T008 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R007 Torrent Download Monitor agent.
- [ ] T009 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R008 Torrent Operator agent.
- [ ] T010 [US1] CONN-QBITTORRENT-AGENT-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
