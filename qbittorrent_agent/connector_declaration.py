"""What Qbittorrent provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Manage your qBittorrent downloads: add, pause and organise torrents, set speed "
        "limits, run searches and automate downloads from RSS feeds."
    ),
    asks=(
        "What is downloading right now, how fast, and which torrents are stalled?",
        "Add this magnet link to the 'linux-isos' category and stop it when the ratio reaches 2.",
        "Set up an RSS rule that downloads new episodes of this show from my feed.",
    ),
    example=ProfileExample(
        tool="qbittorrent_torrents_info",
        arguments={},
        text="Returns the list of torrents with state, progress and speeds; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose='Torrents',
            can_do='List torrents and read their files, properties, pieces, SSL settings and live changes, or export one as a .torrent file.',
            tools=(
                'qbittorrent_torrents_info',
                'qbittorrent_torrents_count',
                'qbittorrent_torrents_files',
                'qbittorrent_torrents_properties',
                'qbittorrent_torrents_piece_availability',
                'qbittorrent_torrents_piece_hashes',
                'qbittorrent_torrents_piece_states',
                'qbittorrent_torrents_ssl_parameters',
                'qbittorrent_torrents_export',
                'qbittorrent_sync_*',
            ),
        ),
        ProfilePurpose(
            purpose='Add and control',
            can_do='Add torrents from links or files, start, stop, recheck, reannounce, rename, move or delete them, and read metadata before adding.',
            tools=(
                'qbittorrent_torrents_add',
                'qbittorrent_torrents_start',
                'qbittorrent_torrents_stop',
                'qbittorrent_torrents_delete',
                'qbittorrent_torrents_recheck',
                'qbittorrent_torrents_reannounce',
                'qbittorrent_torrents_rename',
                'qbittorrent_torrents_rename_file',
                'qbittorrent_torrents_rename_folder',
                'qbittorrent_torrents_set_location',
                'qbittorrent_torrents_set_save_path',
                'qbittorrent_torrents_set_download_path',
                'qbittorrent_torrents_set_comment',
                'qbittorrent_torrents_fetch_metadata',
                'qbittorrent_torrents_parse_metadata',
                'qbittorrent_torrents_save_metadata',
                'qbittorrent_torrents_set_ssl_parameters',
            ),
        ),
        ProfilePurpose(
            purpose='Queue, priority and limits',
            can_do='Reorder the queue, set file priorities, per-torrent speed and share limits, force start, super seeding and sequential download.',
            tools=(
                'qbittorrent_torrents_bottom_prio',
                'qbittorrent_torrents_top_prio',
                'qbittorrent_torrents_increase_prio',
                'qbittorrent_torrents_decrease_prio',
                'qbittorrent_torrents_file_prio',
                'qbittorrent_torrents_download_limit',
                'qbittorrent_torrents_upload_limit',
                'qbittorrent_torrents_set_download_limit',
                'qbittorrent_torrents_set_upload_limit',
                'qbittorrent_torrents_set_share_limits',
                'qbittorrent_torrents_set_force_start',
                'qbittorrent_torrents_set_super_seeding',
                'qbittorrent_torrents_set_auto_management',
                'qbittorrent_torrents_toggle_first_last_piece_prio',
                'qbittorrent_torrents_toggle_sequential_download',
            ),
        ),
        ProfilePurpose(
            purpose='Categories and tags',
            can_do='Create, edit and remove categories and tags and apply them to torrents.',
            tools=(
                'qbittorrent_torrents_categories',
                'qbittorrent_torrents_create_category',
                'qbittorrent_torrents_edit_category',
                'qbittorrent_torrents_remove_categories',
                'qbittorrent_torrents_set_category',
                'qbittorrent_torrents_tags',
                'qbittorrent_torrents_create_tags',
                'qbittorrent_torrents_delete_tags',
                'qbittorrent_torrents_add_tags',
                'qbittorrent_torrents_set_tags',
                'qbittorrent_torrents_remove_tags',
            ),
        ),
        ProfilePurpose(
            purpose='Trackers, peers and web seeds',
            can_do='Read, add, edit and remove the trackers and web seeds of a torrent, and add peers.',
            tools=(
                'qbittorrent_torrents_trackers',
                'qbittorrent_torrents_add_trackers',
                'qbittorrent_torrents_edit_tracker',
                'qbittorrent_torrents_remove_trackers',
                'qbittorrent_torrents_webseeds',
                'qbittorrent_torrents_add_web_seeds',
                'qbittorrent_torrents_edit_web_seed',
                'qbittorrent_torrents_remove_web_seeds',
                'qbittorrent_torrents_add_peers',
            ),
        ),
        ProfilePurpose(
            purpose='Global speed and peers',
            can_do='Read overall speeds and totals, set global limits, switch alternative speed limits and ban peers.',
            tools=(
                'qbittorrent_transfer_*',
            ),
        ),
        ProfilePurpose(
            purpose='RSS',
            can_do='Manage RSS feeds and folders, refresh them, and set up auto-download rules.',
            tools=(
                'qbittorrent_rss_*',
            ),
        ),
        ProfilePurpose(
            purpose='Search',
            can_do='Run searches through the search plugins, read results, download what you find and manage the plugins.',
            tools=(
                'qbittorrent_search_*',
            ),
        ),
        ProfilePurpose(
            purpose='Create torrents',
            can_do='Make a .torrent file from a file or folder on the qBittorrent host.',
            tools=(
                'qbittorrent_torrentcreator_*',
            ),
        ),
        ProfilePurpose(
            purpose='Application settings',
            can_do='Read the version and process info, change preferences, network settings, cookies, API key and web interface data, or shut the application down.',
            tools=(
                'qbittorrent_app_*',
                'qbittorrent_clientdata_*',
            ),
        ),
        ProfilePurpose(
            purpose='Logs',
            can_do='Read the main log and the peer log.',
            tools=(
                'qbittorrent_log_*',
            ),
        ),
        ProfilePurpose(
            purpose='Knowledge graph',
            can_do='Load torrents into the knowledge graph.',
            tools=(
                'qbittorrent_ingest_*',
            ),
        ),
    ),
    settings=(
        ProfileSetting(
            name="QBITTORRENT_URL",
            required=True,
            meaning="Address of your qBittorrent web interface.",
            example="http://qbittorrent.example.com:8080",
        ),
        ProfileSetting(
            name="QBITTORRENT_API_KEY",
            required=False,
            meaning="Web interface API key; set this or a username and password.",
        ),
        ProfileSetting(
            name="QBITTORRENT_USERNAME",
            required=False,
            meaning="Web interface username, used with the password when there is no API key.",
        ),
        ProfileSetting(
            name="QBITTORRENT_PASSWORD",
            required=False,
            meaning="Web interface password.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Qbittorrent",
    profile=PROFILE,
    dashboard=DashboardCard(widget_type="qbittorrent", name="qBittorrent", category="Media", icon="download", env_prefix="QBITTORRENT"),
)
