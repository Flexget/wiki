---
title: series-list
description: Manage series lists.
---

# flexget series-list

Manages the lists of the [`series_list`](../Plugins/List/series_list.md) plugin. If you don't name a list, `series` is used.

## Examples

Add a series. The list is created if it doesn't exist:

```bash
flexget series-list add "my shows" "Harbor Nine"
```

The series is looked up from TVmaze to get its name and identifiers. If it can't be found, the title is used as you typed it. Add the year, such as `"Harbor Nine (2019)"`, or an identifier to get the right one:

```bash
flexget series-list add "my shows" "Harbor Nine" -i tvdb_id=1234567
```

Start from a certain episode or season. This also works for a series that is already on the list:

```bash
flexget series-list add "my shows" "Harbor Nine" --begin S04E01
```

See what's on the list and which tasks follow each series, and remove something:

```bash
flexget series-list list "my shows"
flexget series-list del "my shows" "Harbor Nine"
```

Neither `del` nor `purge` removes the download history of the series. For that, see [`series`](series.md).

## Arguments

<!-- options: series-list -->

### series-list all

Shows all existing series lists.


Supports [output styles](../CLI.md#output-styles).

### series-list list

List series from a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of series list to operate on (Default is 'series'). |

Supports [output styles](../CLI.md#output-styles).

### series-list add

Add a series to a list, or update one that is already there.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of series list to operate on (Default is 'series'). |
| `<series title>` | Title of the series. |
| `-i, --identifiers <identifiers> [<identifiers> ...]` | Can be a string or a list of string with the format tvdb_id=XXX, tvmaze_id=XXX, etc. |
| `-b, --begin <begin>` | First episode or season to get, in the format of SxxEyy, Sxx, yyyy-mm-dd or an episode number. |

### series-list del

Remove a series from a list using its title or ID.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of series list to operate on (Default is 'series'). |
| `<name or id>` | Title or ID of the series. |

### series-list purge

Removes an entire list. The series that were on it are not removed from the database.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of series list to operate on (Default is 'series'). |

<!-- /options -->
