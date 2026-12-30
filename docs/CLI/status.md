---
title: status
description: See when tasks ran and how they did.
---

# flexget status

Shows when each task last ran, whether it succeeded, and how many entries it accepted.

## Examples

```bash
flexget status
```

Show the runs of one task:

```bash
flexget status --task movies
```

Remove tasks that no longer exist from the list:

```bash
flexget status remove "old-*"
```

## Arguments

<!-- options: status -->

| Argument | Description |
| --- | --- |
| `--task TASK` | Limit to results in specified TASK. |
| `--limit NUM` | Limit to NUM results. |

Supports [output styles](../CLI.md#output-styles).

### status remove

Remove a task and all its execution records. Supports glob pattern matching.

| Argument | Description |
| --- | --- |
| `<task>` | Name or glob pattern of the task(s) to remove (e.g., "task-*"). |

<!-- /options -->
