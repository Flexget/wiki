---
title: series
description: See and manage the series FlexGet follows.
---

# flexget series

Works with the database of the [`series`](../Plugins/series.md) plugin.

## Examples

List the series in your configuration, and the releases of one of them:

```bash
flexget series list
flexget series show "Some Show"
```

Start from a certain episode. Earlier ones are ignored:

```bash
flexget series begin "Some Show" S02E01
```

Mark episodes or a season as downloaded:

```bash
flexget series add "Some Show" S01E01 S01E02
flexget series add "Some Show" S01
```

Download an episode again:

```bash
flexget series forget "Some Show" S02E03
```

`forget` also removes it from the [`seen`](seen.md) list. `remove` leaves that alone, so the same release isn't downloaded again. If you don't name an episode, both apply to the whole series.

## Arguments

<!-- options: series -->

### series list

List a summary of the different series being tracked.

| Argument | Description |
| --- | --- |
| `[{configured,unconfigured,all}]` | Limit list to series that are currently in the config or not. |
| `--premieres` | Limit list to series which only have episode 1 (and maybe also 2) downloaded. |
| `--sort-by {name,age}` | Choose list sort attribute. |
| `--descending` | Sort in descending order. |
| `--ascending` | Sort in ascending order. |

Supports [output styles](../CLI.md#output-styles).

### series show

Show the releases FlexGet has seen for a given series.

| Argument | Description |
| --- | --- |
| `<series name>` | The name of the series. |
| `--sort-by {age,identifier}` | Choose releases list sort: age (default) or identifier. |
| `--descending` | Sort in descending order. |
| `--ascending` | Sort in ascending order. |

Supports [output styles](../CLI.md#output-styles).

### series begin

Set the episode to start getting a series from.

| Argument | Description |
| --- | --- |
| `<series name>` | The name of the series. |
| `[<episode id>]` | Episode ID to start getting the series from (e.g. S02E01, 2013-12-11, or 9, depending on how the series is numbered). You can also enter a season ID such as S02. |
| `--forget` | Forget begin episode. |

### series add

Add episode(s) and season(s) to series history.

| Argument | Description |
| --- | --- |
| `<series name>` | The name of the series. |
| `<entity id> [<entity id> ...]` | Episode or season entity ID(s) to add. |
| `--quality <quality>` | Quality string to be stored for all entity ID(s). |

### series forget

Removes episodes or whole series from the entire database (including seen plugin).

| Argument | Description |
| --- | --- |
| `<series name>` | The name of the series. |
| `[<episode id> ...]` | Entity ID(s) to forget (optional). |

### series remove

Removes episodes or whole series from the series database only.

| Argument | Description |
| --- | --- |
| `<series name>` | The name of the series. |
| `[<episode id> ...]` | Episode ID to forget (optional). |

<!-- /options -->

## Environment variables

These change the defaults:

| Variable | Values | Same as |
| --- | --- | --- |
| `FLEXGET_SERIES_LIST_CONFIGURED` | `configured`, `unconfigured`, `all` | `list` with that argument |
| `FLEXGET_SERIES_LIST_PREMIERES` | `yes` | `list --premieres` |
| `FLEXGET_SERIES_LIST_SORTBY_FIELD` | `name`, `age` | `list --sort-by` |
| `FLEXGET_SERIES_LIST_SORTBY_ORDER` | `desc` | `list --descending` |
| `FLEXGET_SERIES_SHOW_SORTBY_FIELD` | `age`, `identifier` | `show --sort-by` |
| `FLEXGET_SERIES_SHOW_SORTBY_ORDER` | `desc` | `show --descending` |
| `FLEXGET_SERIES_ADD_QUALITY` | A [quality](../Qualities.md) | `add --quality` |
