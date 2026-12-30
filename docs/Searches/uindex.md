---
title: UIndex
description: Search UIndex with FlexGet.
---

# UIndex

Searches [UIndex](https://uindex.org/), a public torrent site.

```yaml
from:
  - uindex: tv
```

The value is the category to search: `movies`, `tv`, `game`, `music`, `app`, `xxx`, `anime` or `other`.

!!! note
    The site sometimes asks visitors to prove they are not a robot. FlexGet can't do that, and logs `403 Client Error: Forbidden`.
