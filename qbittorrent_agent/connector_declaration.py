"""What Qbittorrent provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Qbittorrent",
    dashboard=DashboardCard(widget_type="qbittorrent", name="qBittorrent", category="Media", icon="download", env_prefix="QBITTORRENT"),
)
