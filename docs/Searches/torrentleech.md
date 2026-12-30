---
title: TorrentLeech
description: Search TorrentLeech with FlexGet.
---

# TorrentLeech

Searches [TorrentLeech](https://www.torrentleech.org), a private torrent site. You need an account.

```yaml
from:
  - torrentleech:
      username: YOUR_USERNAME
      password: YOUR_PASSWORD
      rss_key: YOUR_RSS_KEY
      category: [Bluray, WEBRip]
```

`rss_key` is in your account settings. If you see a whole address there, use only the part after `https://rss.torrentleech.org/`.

## Options

<!-- plugin: torrentleech -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `rss_key` | text | **required** | Your RSS key. |
| `username` | text | **required** | Your user name. |
| `password` | text | **required** | Your password. |
| `category` | number, `all`, `Cam`, `TS`, `TS/TC`, `DVDRip/DVDScreener`, `WEBRip`, `HDRip`, `BlurayRip`, `DVD-R`, `Bluray`, `4KUpscaled`, `Real4K`, `Boxsets`, `Documentaries`, `Episodes`, `TV Boxsets`, `Episodes HD` |  | One or more categories to search. For a category that is not listed, use its number from the site. |

<!-- /plugin -->
