---
title: series_list
---

# Series List

!!! success ""
    This is part of [managed list](../List.md) plugin system.

Keeps a list of series in FlexGet's own database. Use it to choose what to follow without editing the configuration. The list has shows, not episodes or releases.

```yaml
series_list: <name>
```

The list is created the first time it is used. You can have as many lists as you like.

## Follow the series on a list

Use the list with [configure_series](../configure_series.md):

```yaml
tasks:
  follow:
    rss: http://example.com/feed.xml
    configure_series:
      from:
        series_list: my shows
      settings:
        quality: 720p
    download: /path/to/download
```

Add series to the list from the [command line](/CLI/series-list), no changes to the configuration are needed:

```bash
flexget series-list add "my shows" "Harbor Nine"
```

## Choose where to start

Set the first episode or season to get when adding a series:

```bash
flexget series-list add "my shows" "Harbor Nine" --begin S04E01
```

This works before any task follows the series, and also for a series that is already on the list. It is the same [begin](../series/begin.md) that `flexget series begin` sets. If the configuration has a `begin` for the series, that is used instead.

## Fill the list from another source

```yaml
tasks:
  fill:
    trakt_list:
      account: <trakt account>
      list: watchlist
      type: shows
    accept_all: yes
    list_add:
      - series_list: my shows
```

[list_remove](list_remove.md) removes series in the same way.

## Filter with the list

[list_match](list_match.md) accepts entries that are about a series on the list:

```yaml
list_match:
  from:
    - series_list: my shows
  remove_on_match: no
```

Without `remove_on_match: no`, the series is removed from the list after the first match. `list_match` doesn't keep track of episodes. Use `configure_series` for downloading.

## How series are matched

1. By any identifier that both have, such as `tvdb_id`, `tvmaze_id` or `trakt_show_id`. Lookup plugins, such as [thetvdb_lookup](../thetvdb_lookup.md), add these to entries.
2. Otherwise by name or [alternate name](../series/alternate_name.md). The name is read from the title if the entry doesn't have `series_name`.

The year is a part of the name: `Harbor Nine` and `Harbor Nine (2019)` are different series, unless they share an identifier.

## Shared with the series plugin

A list is a named group of the series that the [series](../series.md) plugin tracks, not a copy of them:

- The download history and begin of a series are the same everywhere, and a series can be on many lists.
- Removing a series from a list, or the whole list, doesn't remove its history.
- Removing a whole series with `flexget series remove` or `flexget series forget` also takes it off all lists.

## Command line and API

See [`flexget series-list`](/CLI/series-list) for managing lists from the command line.

The [API](/API) has endpoints for lists under `/api/series_list/`. To get the series on a list, use `/api/series/?list_id=1&in_config=all`.
