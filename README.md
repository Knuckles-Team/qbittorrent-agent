# Qbittorrent

[Pages](https://knuckles-team.github.io/qbittorrent-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=qbittorrent-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/qbittorrent-agent)](https://pypi.org/project/qbittorrent-agent/) [![License](https://img.shields.io/pypi/l/qbittorrent-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/qbittorrent-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/qbittorrent-agent/actions/workflows/connector.yml)

Manage your qBittorrent downloads: add, pause and organise torrents, set speed limits, run searches and automate downloads from RSS feeds.

## What you can ask

- What is downloading right now, how fast, and which torrents are stalled?
- Add this magnet link to the 'linux-isos' category and stop it when the ratio reaches 2.
- Set up an RSS rule that downloads new episodes of this show from my feed.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Qbittorrent tools")`. Arbora serves this connector as the fleet server `qbittorrent-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `qbittorrent-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install qbittorrent-agent
QBITTORRENT_URL=http://qbittorrent.example.com:8080 qbittorrent-agent --transport stdio
```

## Example

Returns the list of torrents with state, progress and speeds; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "qbittorrent-agent",
        "tool": "qbittorrent_torrents_info",
        "arguments": {},
    },
)
```

## Tools by purpose

122 tools; 45 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Torrents | List torrents and read their files, properties, pieces, SSL settings and live changes, or export one as a .torrent file. | none |
| Add and control | Add torrents from links or files, start, stop, recheck, reannounce, rename, move or delete them, and read metadata before adding. | `qbittorrent_torrents_add`, `qbittorrent_torrents_delete`, `qbittorrent_torrents_fetch_metadata`, `qbittorrent_torrents_parse_metadata`, `qbittorrent_torrents_reannounce`, `qbittorrent_torrents_recheck`, `qbittorrent_torrents_rename`, `qbittorrent_torrents_rename_file`, `qbittorrent_torrents_rename_folder`, `qbittorrent_torrents_set_comment`, `qbittorrent_torrents_set_download_path`, `qbittorrent_torrents_set_location`, `qbittorrent_torrents_set_save_path`, `qbittorrent_torrents_set_ssl_parameters`, `qbittorrent_torrents_start`, `qbittorrent_torrents_stop` |
| Queue, priority and limits | Reorder the queue, set file priorities, per-torrent speed and share limits, force start, super seeding and sequential download. | `qbittorrent_torrents_bottom_prio`, `qbittorrent_torrents_decrease_prio`, `qbittorrent_torrents_file_prio`, `qbittorrent_torrents_increase_prio`, `qbittorrent_torrents_set_auto_management`, `qbittorrent_torrents_set_download_limit`, `qbittorrent_torrents_set_force_start`, `qbittorrent_torrents_set_share_limits`, `qbittorrent_torrents_set_super_seeding`, `qbittorrent_torrents_set_upload_limit`, `qbittorrent_torrents_toggle_first_last_piece_prio`, `qbittorrent_torrents_toggle_sequential_download`, `qbittorrent_torrents_top_prio` |
| Categories and tags | Create, edit and remove categories and tags and apply them to torrents. | `qbittorrent_torrents_add_tags`, `qbittorrent_torrents_create_category`, `qbittorrent_torrents_create_tags`, `qbittorrent_torrents_delete_tags`, `qbittorrent_torrents_edit_category`, `qbittorrent_torrents_remove_categories`, `qbittorrent_torrents_remove_tags`, `qbittorrent_torrents_set_category`, `qbittorrent_torrents_set_tags` |
| Trackers, peers and web seeds | Read, add, edit and remove the trackers and web seeds of a torrent, and add peers. | `qbittorrent_torrents_add_peers`, `qbittorrent_torrents_add_trackers`, `qbittorrent_torrents_add_web_seeds`, `qbittorrent_torrents_edit_tracker`, `qbittorrent_torrents_edit_web_seed`, `qbittorrent_torrents_remove_trackers`, `qbittorrent_torrents_remove_web_seeds` |
| Global speed and peers | Read overall speeds and totals, set global limits, switch alternative speed limits and ban peers. | `qbittorrent_transfer_ban_peers`, `qbittorrent_transfer_set_download_limit`, `qbittorrent_transfer_set_speed_limits_mode`, `qbittorrent_transfer_set_upload_limit`, `qbittorrent_transfer_toggle_speed_limits_mode` |
| RSS | Manage RSS feeds and folders, refresh them, and set up auto-download rules. | `qbittorrent_rss_add_feed`, `qbittorrent_rss_add_folder`, `qbittorrent_rss_mark_as_read`, `qbittorrent_rss_move_item`, `qbittorrent_rss_refresh_item`, `qbittorrent_rss_remove_item`, `qbittorrent_rss_remove_rule`, `qbittorrent_rss_rename_rule`, `qbittorrent_rss_set_feed_url`, `qbittorrent_rss_set_rule` |
| Search | Run searches through the search plugins, read results, download what you find and manage the plugins. | `qbittorrent_search_delete`, `qbittorrent_search_enable_plugin`, `qbittorrent_search_install_plugin`, `qbittorrent_search_start`, `qbittorrent_search_stop`, `qbittorrent_search_uninstall_plugin`, `qbittorrent_search_update_plugins` |
| Create torrents | Make a .torrent file from a file or folder on the qBittorrent host. | `qbittorrent_torrentcreator_add_task`, `qbittorrent_torrentcreator_delete_task` |
| Application settings | Read the version and process info, change preferences, network settings, cookies, API key and web interface data, or shut the application down. | `qbittorrent_app_delete_api_key`, `qbittorrent_app_rotate_api_key`, `qbittorrent_app_send_test_email`, `qbittorrent_app_set_cookies`, `qbittorrent_app_set_preferences`, `qbittorrent_app_shutdown`, `qbittorrent_clientdata_store` |
| Logs | Read the main log and the peer log. | none |
| Knowledge graph | Load torrents into the knowledge graph. | `qbittorrent_ingest_torrents` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `QBITTORRENT_URL` | yes | Address of your qBittorrent web interface. |
| `QBITTORRENT_API_KEY` | no | Web interface API key; set this or a username and password. |
| `QBITTORRENT_USERNAME` | no | Web interface username, used with the password when there is no API key. |
| `QBITTORRENT_PASSWORD` | no | Web interface password. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
