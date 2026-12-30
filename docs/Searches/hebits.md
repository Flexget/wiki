---
title: HeBits
description: Search HeBits with FlexGet.
---

# HeBits

Searches [HeBits](https://hebits.net/), a private torrent site. You need an account.

```yaml
from:
  - hebits:
      userid: 12345
      session: YOUR_SESSION_COOKIE
      category: movies
```

Your user ID and session are in the site's [cookies](../Searches.md#find-your-cookies).

## Options

<!-- plugin: hebits -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `userid` | number | **required** | Your user ID. |
| `session` | text | **required** | The value of the `session` cookie. |
| `category` | `movies`, `tv`, `theater`, `software`, `games`, `music`, `books`, `movies_packs`, `porno`, `other` |  | The category to search. All of them if left out. |
| `free` | `yes`, `no` |  | Has no effect in FlexGet 3.24. |
| `double` | `yes`, `no` |  | Has no effect in FlexGet 3.24. |
| `triple` | `yes`, `no` |  | Has no effect in FlexGet 3.24. |
| `order_by` | `time`, `year`, `size`, `snatched`, `seeders`, `leechers`, `random` | `time` | What to sort the results by. |
| `order_desc` | `yes`, `no` | `yes` | Sort in descending order. |

<!-- /plugin -->

The results have the fields `torrent_freeleech`, `torrent_double_up` and `torrent_triple_up`. To download only freeleech torrents, use [`if`](../Plugins/if.md) in the task:

```yaml
if:
  - torrent_freeleech: accept
```
