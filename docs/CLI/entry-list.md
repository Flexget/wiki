---
title: entry-list
description: Manage entry lists.
---

# flexget entry-list

Manages the lists of the [`entry_list`](../Plugins/List/entry_list.md) plugin. If you don't name a list, `entries` is used.

## Examples

Add an entry. The list is created if it doesn't exist:

```bash
flexget entry-list add mylist "Some Title" "http://example.com/file.torrent" --attributes imdb_id=tt1254207
```

Adding a title that is already on the list replaces all its attributes.

See what's on the list. The numbers it shows can be used in place of titles:

```bash
flexget entry-list list mylist
flexget entry-list show mylist 1
flexget entry-list del mylist 1
```

## Arguments

<!-- options: entry-list -->

### entry-list all

Shows all existing entry lists.


Supports [output styles](../CLI.md#output-styles).

### entry-list list

List entries from a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of entry list to operate on. |

Supports [output styles](../CLI.md#output-styles).

### entry-list show

Show entry fields.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of entry list to operate on. |
| `<entry>` | Can be entry title or ID. |

Supports [output styles](../CLI.md#output-styles).

### entry-list add

Add an entry to a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of entry list to operate on. |
| `<entry title>` | Title of the entry. |
| `<url>` | URL of the entry. |
| `--attributes <attributes> [<attributes> ...]` | Can be a string or a list of string with the format imdb_id=XXX, tmdb_id=XXX, etc. |

### entry-list del

Remove an entry from a list using its title or ID.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of entry list to operate on. |
| `<entry>` | Can be entry title or ID. |

### entry-list purge

Removes an entire list with all of its entries. Use this with caution.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of entry list to operate on. |

<!-- /options -->
