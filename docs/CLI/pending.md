---
title: pending
description: Approve or reject entries that wait for you.
---

# flexget pending

Tasks with the [`pending_approval`](../Plugins/pending_approval.md) plugin hold their entries until you approve them.

## Examples

```bash
flexget pending list
```

Approve one entry by its number, or all of them:

```bash
flexget pending approve 3
flexget pending approve all
```

Approved entries are accepted the next time the task runs.

## Arguments

<!-- options: pending -->

### pending list

Shows all existing pending entries.

| Argument | Description |
| --- | --- |
| `--task-name TASK_NAME` | Filter by task name. |
| `--pending` | Show only pending entries. |
| `--approved` | Show only approved entries. |

Supports [output styles](../CLI.md#output-styles).

### pending approve

Approve pending entries.

| Argument | Description |
| --- | --- |
| `<selection>` | Entity ID or 'all' to approve all pending entries. |

### pending reject

Reject pending entries.

| Argument | Description |
| --- | --- |
| `<selection>` | Entity ID or 'all' to approve all pending entries. |

### pending clear

Clear all pending entries.

| Argument | Description |
| --- | --- |
| `--task-name TASK_NAME` | Filter by task name. |

<!-- /options -->
