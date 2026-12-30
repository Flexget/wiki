---
title: AlphaRatio
description: Search AlphaRatio with FlexGet.
---

# AlphaRatio

Searches [AlphaRatio](https://alpharatio.cc/), a private torrent site. You need an account.

```yaml
from:
  - alpharatio:
      username: YOUR_USERNAME
      password: YOUR_PASSWORD
      category: [tvhd, tvpackhd]
```

## Options

<!-- plugin: alpharatio -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `username` | text | **required** | Your user name. |
| `password` | text | **required** | Your password. |
| `category` | `tvsd`, `tvhd`, `tvuhd`, `tvdvdrip`, `tvpacksd`, `tvpackhd`, `tvpackuhd`, `moviesd`, `moviehd`, `movieuhd`, `moviepacksd`, `moviepackhd`, `moviepackuhd`, `moviexxx`, `bluray`, `animesd`, `animehd`, `gamespc`, `gamesxbox`, `gamesps`, `gamesnin`, `appswindows`, `appsmac`, `appslinux`, `appsmobile`, `filter_cat[0]dayXXX`, `ebook`, `audiobook`, `music`, `misc` |  | One or more categories to search. All of them if left out. |
| `order_by` | `seeders`, `leechers`, `time`, `size`, `year`, `snatched` | `time` | What to sort the results by. |
| `order_desc` | `yes`, `no` | `yes` | Sort in descending order. |
| `scene` | `yes`, `no` |  | `yes` for scene releases only, `no` for other releases only. Both if left out. |
| `leechstatus` | `normal`, `freeleech`, `neutral leech`, `either` | `normal` | Only find torrents with this download status. |

<!-- /plugin -->
