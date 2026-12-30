---
title: TorrentDay
description: Search TorrentDay with FlexGet.
---

# TorrentDay

Searches [TorrentDay](https://www.torrentday.com), a private torrent site. You need an account.

```yaml
from:
  - torrentday:
      uid: "12345"
      passkey: YOUR_PASS_COOKIE
      cfduid: YOUR_CFDUID_COOKIE
      rss_key: YOUR_RSS_KEY
      category: tvHDx264
```

- `uid`, `passkey` and `cfduid` are the `uid`, `pass` and `__cfduid` [cookies](../Searches.md#find-your-cookies). They are not what you log in with.
- `rss_key` is on your profile page.

!!! note
    Cloudflare stopped using the `__cfduid` cookie in 2021, so you may not have it. FlexGet still requires the option. Try it with any text.

## Options

<!-- plugin: torrentday -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `rss_key` | text | **required** | Your RSS key. |
| `uid` | number, text | **required** | The value of the `uid` cookie. |
| `passkey` | text | **required** | The value of the `pass` cookie. |
| `cfduid` | text | **required** | The value of the `__cfduid` cookie. |
| `category` | number, `all`, `mov4k`, `mov480p`, `movHD`, `movBD`, `movDVD`, `movMP4`, `movNonEnglish`, `movPACKS`, `movSDx264`, `movX265`, `movXVID`, `tv480p`, `tvBRD`, `tvDVD`, `tvDVDrip`, `tvMOBILE`, `tvNonEnglish`, `tvPACKS`, `tvSDx264`, `tvHDx264`, `tvX265`, `tvXVID` |  | One or more categories to search. For a category that is not listed, use its number from the site. |

<!-- /plugin -->
