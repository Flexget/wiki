---
title: Install
description: Install FlexGet, write a first configuration and run it automatically.
---

# Install FlexGet

Four steps take you from nothing to FlexGet running by itself. You need a terminal for all of them.

!!! info ""
    Prefer containers? Use the [Docker image](Install/Docker.md). For a Synology NAS, see [Synology](Install/Synology.md). Both cover step 1, then come back here for step 2.

## 1. Install

[uv](https://docs.astral.sh/uv/) installs FlexGet in its own environment and downloads a suitable Python if you don't have one.

Install uv:

=== "Linux"

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

=== "macOS"

    ```bash
    brew install uv
    ```

    Without [Homebrew](https://brew.sh/), use the Linux command.

=== "Windows"

    ```powershell
    winget install --id=astral-sh.uv -e
    ```

Open a new terminal, then install FlexGet:

```bash
uv tool install "flexget[locked]"
```

`locked` installs the exact dependency versions FlexGet is tested with.

Check that it works:

```bash
flexget -V
```

This prints the installed version. If the command isn't found, run `uv tool update-shell` and open a new terminal.

## 2. Create a configuration

FlexGet reads its instructions from a file called `config.yml`. Create it here:

| System | Location |
| --- | --- |
| Linux, macOS | `~/.flexget/config.yml` |
| Windows | `C:\Users\YOURUSER\flexget\config.yml` |
| Docker | `config.yml` in the directory you mounted as `/config` |

Start with something small. This task reads a feed and downloads new episodes of one series:

```yaml
tasks:
  my first task:
    rss: http://example.com/torrents.xml
    series:
      - some series
    download: ~/torrents/
```

Indentation matters in this file, and it must be spaces rather than tabs. The [configuration guide](/Configuration) explains the format, and the [examples](Examples.md) are complete configurations you can copy.

## 3. Try it

Check the file for mistakes:

```bash
flexget check
```

See what would happen, without downloading anything:

```bash
flexget --test execute
```

When the result looks right, run it for real:

```bash
flexget execute
```

FlexGet keeps its database and `flexget.log` in the same directory as `config.yml`.

!!! info ""
    With Docker, run these inside the container: `docker compose exec flexget flexget check`.

## 4. Run it automatically

FlexGet can stay running in the background and execute your tasks every hour. [Run automatically](Install/Autostart.md) shows how to start it with your computer.

With Docker this is already taken care of.

## Extras for some plugins

Some plugins need additional libraries. Name them in the brackets when installing:

```bash
uv tool install "flexget[locked,transmission,telegram]"
```

You can run this at any time to change the extras of an existing installation. List all the ones you want, because the new list replaces the old one.

| Extra | Needed by |
| --- | --- |
| `boto3` | [sns](Plugins/sns.md) |
| `deluge` | [deluge](Plugins/deluge.md), [from_deluge](Plugins/from_deluge.md) |
| `ftp` | [ftp_list](Plugins/ftp_list.md) |
| `libtorrent` | [convert_magnet](Plugins/convert_magnet.md) |
| `matrix` | [matrix](Plugins/Notifiers/matrix.md) |
| `plexapi` | [plex_watchlist](Plugins/List/plex_watchlist.md) |
| `qbittorrent` | [from_qbittorrent](Plugins/from_qbittorrent.md) |
| `rarfile` | [decompress](Plugins/decompress.md) and [archives](Plugins/archives.md), for RAR archives |
| `sftp` | [sftp_list](Plugins/sftp_list.md), [sftp_download](Plugins/sftp_download.md), [sftp_upload](Plugins/sftp_upload.md), [free_space](Plugins/free_space.md) for remote servers |
| `subliminal` | [subliminal](Plugins/subliminal.md), [check_subtitles](Plugins/check_subtitles.md), [subtitle_list](Plugins/List/subtitle_list.md) |
| `telegram` | [telegram](Plugins/Notifiers/telegram.md) |
| `transmission` | [transmission](Plugins/transmission.md), [from_transmission](Plugins/from_transmission.md) |
| `all` | Everything above |

If a plugin page tells you to `pip install` some other package, add it with `--with`:

```bash
uv tool install "flexget[locked]" --with PACKAGE
```

## Updating

See [Upgrade](Upgrade.md).

## Uninstalling

```bash
uv tool uninstall flexget
```

Your configuration and database are left in place.

## Other ways to install

- [Docker](Install/Docker.md), for servers and NAS devices
- [Synology](Install/Synology.md)
- [pip](Install/pip.md), if you manage Python environments yourself
- [From source](Install/Source.md), to develop FlexGet or run the latest unreleased code

If you get stuck, see [how to ask for help](Help.md).
