---
title: Botarr
description: Search XDCC packs through Botarr.
---

# Botarr

Searches XDCC packs, files offered by bots on IRC, through [Botarr](https://github.com/ddonindia/Botarr). Botarr searches several sites at once.

```yaml
from:
  - botarr_search:
      url: http://localhost:3001
```

Only Botarr can download the results, so use the [`botarr`](../Plugins/botarr.md) plugin in the same task. That page has a complete example.

## Options

<!-- plugin: botarr_search -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `url` | URL | **required** | Address of Botarr. |
| `query` | text |  | What to search for. With `discover`, this is a [template](../Jinja.md), and the title of the entry if not set. |
| `providers` | list of text |  | Sites to search: `NIBL`, `SkullXDCC`, `XDCC.eu` or `XDCC.rocks`. All of them if not set. |
| `max_results` | number | `20` | How many results to use from each search. |

<!-- /plugin -->

## Use without discover

Unlike most search plugins, this also works as an input of a task. Then `query` is required, and is used as it is:

```yaml
tasks:
  xdcc:
    botarr_search:
      url: http://localhost:3001
      query: My Favorite Show 1080p
    series:
      - My Favorite Show
    botarr:
      url: http://localhost:3001
```

## Fields

| Field | Contents |
| --- | --- |
| `content_size`, `botarr_size` | Size in bytes, if known |
| `botarr_size_str` | Size as shown by the site |
| `botarr_gets` | How many times the pack has been downloaded, if known |
| `botarr_network`, `botarr_channel`, `botarr_bot` | Where the file is offered |
| `botarr_slot` | Number of the pack |
