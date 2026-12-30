---
title: regexp-list
description: Manage lists of regular expressions.
---

# flexget regexp-list

Manages the lists of the [`regexp_list`](../Plugins/List/regexp_list.md) plugin. If you don't name a list, `regexps` is used.

!!! warning ""
    `flexget regexp-list list` fails with an error in FlexGet 3.24.0. The other commands work.

## Examples

```bash
flexget regexp-list add myregexps "some.*show"
flexget regexp-list del myregexps "some.*show"
```

## Arguments

<!-- options: regexp-list -->

### regexp-list all

Shows all existing regexp lists.


Supports [output styles](../CLI.md#output-styles).

### regexp-list list

List regexp from a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of regexp list to operate on. |

Supports [output styles](../CLI.md#output-styles).

### regexp-list add

Add a regexp to a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of regexp list to operate on. |
| `<regexp>` | The regexp. |

### regexp-list del

Remove a regexp from a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of regexp list to operate on. |
| `<regexp>` | The regexp. |

### regexp-list purge

Removes an entire list. Use with caution!

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of regexp list to operate on. |

<!-- /options -->
