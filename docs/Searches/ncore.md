---
title: nCore
description: Search nCore with FlexGet.
---

# nCore

Searches [nCore](https://ncore.pro), a private Hungarian torrent site. You need an account.

```yaml
from:
  - ncore:
      username: YOUR_USERNAME
      password: YOUR_PASSWORD
      category: [hd, hdser]
```

## Options

<!-- plugin: ncore -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `username` | text | **required** | Your user name. |
| `password` | text | **required** | Your password. |
| `category` | list of `hd`, `dvd_hun`, `all`, `xvid`, `dvdser_hun`, `xvidser_hun`, `dvd9`, `dvd`, `hdser`, `dvdser`, `hd_hun`, `xvid_hun`, `xvidser`, `dvd9_hun`, `hdser_hun` |  | A list of categories to search. |
| `sort_by` | `default`, `date`, `size`, `seeds`, `leechers`, `downloads` | `default` | What to sort the results by. |
| `sort_reverse` | `yes`, `no` | `no` | Reverse the order. |

<!-- /plugin -->
