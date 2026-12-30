---
title: Nyaa
description: Search Nyaa with FlexGet.
---

# Nyaa

Searches [Nyaa](https://nyaa.si/), a public torrent site for anime and other East Asian media.

```yaml
from:
  - nyaa: anime eng
```

## Options

```yaml
from:
  - nyaa:
      category: anime eng
      filter: trusted only
```

<!-- plugin: nyaa -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `category` | `all`, `anime`, `anime amv`, `anime eng`, `anime non-eng`, `anime raw`, `audio`, `audio lless`, `audio lossy`, `lit`, `lit eng`, `lit non-eng`, `lit raw`, `liveact`, `liveact eng`, `liveact idol`, `liveact non-eng`, `liveact raw`, `pics`, `pics graphics`, `pics photos`, `software`, `software apps`, `software games` |  | The category to search. |
| `filter` | `all`, `filter remakes`, `trusted only` |  | Leave out some of the results. |

<!-- /plugin -->
