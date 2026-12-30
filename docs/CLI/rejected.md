---
title: rejected
description: See and clear remembered rejections.
---

# flexget rejected

Some plugins ask FlexGet to remember a rejection for a while, so that the same entry isn't checked again on every run. The [`remember_rejected`](../Plugins/remember_rejected.md) plugin does this.

Clear the list after changing your filters, if you want old entries to be considered again:

```bash
flexget rejected clear
```

## Arguments

<!-- options: rejected -->

### rejected list

List all the entries that have been rejected.


Supports [output styles](../CLI.md#output-styles).

### rejected clear

Clear all rejected entries from database, so they can be retried.

<!-- /options -->
