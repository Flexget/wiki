---
title: LimeTorrents
description: Search LimeTorrents with FlexGet.
---

# LimeTorrents

Searches LimeTorrents, a public torrent site.

```yaml
from:
  - limetorrents: yes
```

## Options

```yaml
from:
  - limetorrents:
      category: tv
      order_by: seeds
```

<!-- plugin: limetorrents -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `category` | `all`, `anime`, `applications`, `games`, `movies`, `music`, `tv`, `other` | `all` | The category to search. |
| `order_by` | `date`, `seeds` | `date` | What to sort the results by. |

<!-- /plugin -->
