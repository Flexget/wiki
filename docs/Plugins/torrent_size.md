---
title: torrent_size
---

# Torrent size

**Removed in r1202, replaced by [content_size](content_size.md)**

Reject torrents based on size. As this plugin only **Rejects**, you need to accept entries with some other filter (ie. [accept_all](accept_all.md), [series](series.md) etc.)

### Example:

```
torrent_size:
  min: 12
  max: 1200
```

Size is given in MB
