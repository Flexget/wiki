---
title: botarr_history
description: Create entries from the download history of Botarr.
---

# Botarr history

Creates an entry for each download in the history of [Botarr](https://github.com/ddonindia/Botarr). Use it to do something when a download finishes or fails.

```yaml
botarr_history:
  url: http://localhost:3001
  status: completed
```

To send downloads to Botarr, use the [`botarr`](botarr.md) plugin.

## Options

<!-- plugin: botarr_history -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `url` | URL | **required** | Address of Botarr. |
| `status` | `completed`, `failed`, `cancelled`, `downloading`, `all` | `all` | Only include downloads with this status. |
| `limit` | number | `50` | How many of the latest downloads with that status to look at. |
| `only_new` | `yes`, `no` | `yes` | Leave out downloads that the task has already seen. |

<!-- /plugin -->

!!! note
    With `only_new`, a download is included again when its status changes. With `status: all`, the same download can appear first when it is added and again when it completes. Set `status: completed` to get each finished download once.

## Example

Send a notification of finished downloads:

```yaml
tasks:
  xdcc-finished:
    botarr_history:
      url: http://localhost:3001
      status: completed
    accept_all: yes
    notify:
      entries:
        title: Download finished
        message: "{{ title }} from {{ botarr_bot }}"
        via:
          - pushover:
              user_key: YOUR_USER_KEY
```

## Fields

| Field | Contents |
| --- | --- |
| `title` | Name of the file |
| `content_size`, `botarr_size` | Size in bytes, if known |
| `botarr_transfer_id` | ID of the download in Botarr |
| `botarr_status` | Status, such as `completed` or `failed` |
| `botarr_error` | Why the download failed |
| `botarr_network`, `botarr_channel`, `botarr_bot` | Where the file came from |
| `botarr_slot` | Number of the pack |
| `botarr_created_at` | When the download was added |
| `botarr_completed_at` | When the download finished, or last changed if it hasn't |
