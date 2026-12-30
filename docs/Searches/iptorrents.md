---
title: IPTorrents
description: Search IPTorrents with FlexGet.
---

# IPTorrents

Searches [IPTorrents](https://iptorrents.com), a private torrent site. You need an account.

```yaml
from:
  - iptorrents:
      rss_key: YOUR_PASSKEY
      uid: 12345
      password: YOUR_PASS_COOKIE
      category: [TV-x264, TV-Web-DL]
```

- `rss_key` is called "Passkey" on your account page.
- `uid` and `password` are the `uid` and `pass` [cookies](../Searches.md#find-your-cookies). `password` is not the password you log in with.

## Options

<!-- plugin: iptorrents -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `rss_key` | text | **required** | Your passkey. |
| `uid` | number, text | **required** | The value of the `uid` cookie. |
| `password` | text | **required** | The value of the `pass` cookie. |
| `category` | number, `All`, `Movie-all`, `Movie-3D`, `Movie-480p`, `Movie-4K`, `Movie-BD-R`, `Movie-BD-Rip`, `Movie-Cam`, `Movie-DVD-R`, `Movie-HD-Bluray`, `Movie-Kids`, `Movie-MP4`, `Movie-Non-English`, `Movie-Packs`, `Movie-Web-DL`, `Movie-x265`, `Movie-XviD`, `TV-all`, `TV-Documentaries`, `TV-Sports`, `TV-480p`, `TV-BD`, `TV-DVD-R`, `TV-DVD-Rip`, `TV-Mobile`, `TV-Non-English`, `TV-Packs`, `TV-Packs-Non-English`, `TV-SD-x264`, `TV-x264`, `TV-x265`, `TV-XVID`, `TV-Web-DL` |  | One or more categories to search. For a category that is not listed, use its number from the site. |
| `free` | `yes`, `no` | `no` | Only find freeleech torrents. |

<!-- /plugin -->

## Too many requests

If the site answers `429: Too Many Requests`, make FlexGet wait longer between searches with [`domain_delay`](../Plugins/domain_delay.md).
