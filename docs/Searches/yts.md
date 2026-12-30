---
title: YTS
description: Search YTS with FlexGet.
---

# YTS

Searches YTS, a public torrent site for movies. It searches by IMDb ID if the entry has one, otherwise by title.

```yaml
from:
  - yts: yes
```

There are no options. The titles of the results contain the name and year of the movie, but check that the quality is what you expect before you rely on the [`quality`](../Plugins/quality.md) plugin.
