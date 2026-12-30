---
title: backlog
description: See and clear entries kept for later.
---

# flexget backlog

Some plugins, such as [`delay`](../Plugins/delay.md) and series with a [`timeframe`](../Plugins/series/timeframe.md), need entries to stay available after they disappear from the feed. The backlog keeps them.

```bash
flexget backlog list tv
```

## Arguments

<!-- options: backlog -->

| Argument | Description |
| --- | --- |
| `{list,clear}` | Choose to show items in backlog, or clear all of them. |
| `[<task>]` | Limit to specific task (if supplied). |

Supports [output styles](../CLI.md#output-styles).

<!-- /options -->
