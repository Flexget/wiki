---
title: botarr
description: Download XDCC packs with Botarr.
---

# Botarr

Sends accepted entries to [Botarr](https://github.com/ddonindia/Botarr), a download manager for XDCC, the file transfers offered by bots on IRC.

```yaml
botarr:
  url: http://localhost:3001
```

The `url` of the entries must be in the form `irc://network/channel/bot/pack`. Other entries fail. The [`botarr_search`](../Searches/botarr_search.md) plugin creates entries with the right address.

## Options

<!-- plugin: botarr -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `url` | URL | **required** | Address of Botarr. |
| `priority` | `low`, `normal`, `high`, `urgent` | `normal` | Priority of the download in Botarr. |
| `poll_for_result` | `yes`, `no` | `no` | Wait for each download to finish. See [below](#wait-for-the-download). |
| `poll_interval` | number | `15` | Seconds between checks when waiting. At least 5. |
| `poll_timeout` | number | `3600` | How many seconds to wait for each download. At least 60. |

<!-- /plugin -->

Entries that Botarr already has are not downloaded again, and don't fail.

## Example

Search for the next episode of each series, and download it with Botarr:

```yaml
tasks:
  search-xdcc:
    series:
      - My Favorite Show:
          begin: S01E01
          quality: 720p+
    discover:
      what:
        - next_series_episodes: yes
      from:
        - botarr_search:
            url: http://localhost:3001
      interval: 12 hours
    botarr:
      url: http://localhost:3001
```

## Wait for the download

Normally FlexGet only hands the download over to Botarr. With `poll_for_result`, the task waits until the download finishes, and the entry fails if the download fails or is cancelled. If it takes longer than `poll_timeout`, FlexGet stops waiting and the entry stays accepted.

FlexGet waits for one download at a time, and other tasks don't run meanwhile. To act on finished downloads without waiting, use [`botarr_history`](botarr_history.md) in another task.

## Fields

| Field | Contents |
| --- | --- |
| `botarr_transfer_id` | ID of the download in Botarr |
| `botarr_status` | `completed`, `failed` or `cancelled`. Only with `poll_for_result`. |
| `botarr_filename` | Name of the downloaded file. Only with `poll_for_result`. |
| `botarr_size` | Size of the downloaded file in bytes. Only with `poll_for_result`. |
