---
title: The Pirate Bay
description: Search The Pirate Bay with FlexGet.
---

# The Pirate Bay

Searches The Pirate Bay, a public torrent site.

```yaml
from:
  - piratebay: yes
```

## Options

```yaml
from:
  - piratebay:
      category: highres tv
      sort_by: seeds
```

<!-- plugin: piratebay -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `url` | URL | `https://apibay.org` | Address of the site's API. FlexGet does not search the website itself. |
| `category` | `all`, `audio`, `music`, `video`, `movies`, `tv`, `highres movies`, `highres tv`, `comics`, number |  | The category to search. For a category that is not listed, use its number from the site. |
| `sort_by` | `default`, `date`, `size`, `seeds`, `leechers` |  | What to sort the results by. |
| `sort_reverse` | `yes`, `no` |  | Reverse the order. |

<!-- /plugin -->

To read the site's latest torrents without searching, see [`from_piratebay`](../Plugins/from_piratebay.md).
