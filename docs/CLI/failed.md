---
title: failed
description: See and clear remembered failures.
---

# flexget failed

When handling an accepted entry fails, the [`retry_failed`](../Plugins/retry_failed.md) plugin tries it again later, and gives up after several attempts.

See what failed and why:

```bash
flexget failed list
```

Clear the list so that everything can be tried again:

```bash
flexget failed clear
```

## Arguments

<!-- options: failed -->

### failed list

List all the entries that have had failures.


Supports [output styles](../CLI.md#output-styles).

### failed clear

Clear all failures from database, so they can be retried.

<!-- /options -->
