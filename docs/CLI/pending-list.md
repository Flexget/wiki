---
title: pending-list
description: Manage pending lists.
---

# flexget pending-list

Manages the lists of the [`pending_list`](../Plugins/List/pending_list.md) plugin, where entries wait until you approve them. If you don't name a list, `pending` is used.

## Examples

See what's waiting. The numbers it shows can be used in place of titles:

```bash
flexget pending-list list mylist
flexget pending-list approve mylist 1
flexget pending-list reject mylist 2
```

Add an entry that is approved from the start:

```bash
flexget pending-list add mylist "Some Title" "http://example.com/file.torrent" --approved
```

## Arguments

<!-- options: pending-list -->

### pending-list all

Shows all existing pending lists.


Supports [output styles](../CLI.md#output-styles).

### pending-list list

List pending entries from a pending list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |

Supports [output styles](../CLI.md#output-styles).

### pending-list show

Show entry fields.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |
| `<entry>` | Can be entry title or ID. |

Supports [output styles](../CLI.md#output-styles).

### pending-list add

Add a entry to a pending list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |
| `<entry title>` | Title of the entry. |
| `<url>` | URL of the entry. |
| `--attributes <attributes> [<attributes> ...]` | Can be a string or a list of string with the format imdb_id=XXX, tmdb_id=XXX, etc. |
| `--approved` | Add an entry as approved. |

### pending-list approve

Mark a pending entry as approved.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |
| `<entry>` | Can be entry title or ID. |

### pending-list reject

Mark a pending entry as rejected.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |
| `<entry>` | Can be entry title or ID. |

### pending-list del

Remove an entry from a pending list using its title or ID.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |
| `<entry>` | Can be entry title or ID. |

### pending-list purge

Removes an entire pending list with all of its entries. Use this with caution.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of pending list to operate on. |

<!-- /options -->
