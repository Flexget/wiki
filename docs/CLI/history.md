---
title: history
description: List what FlexGet has accepted.
---

# flexget history

Lists entries that have been accepted, with the newest last.

## Examples

```bash
flexget history
```

Search a longer history of one task:

```bash
flexget history --task movies --search "Big Buck" --limit 200
```

## Arguments

<!-- options: history -->

| Argument | Description |
| --- | --- |
| `--limit NUM` | Limit to NUM results. |
| `--search TERM` | Limit to results that contain TERM. |
| `--task TASK` | Limit to results in specified TASK. |
| `-s, --short` | Shorter output. |

Supports [output styles](../CLI.md#output-styles).

<!-- /options -->
