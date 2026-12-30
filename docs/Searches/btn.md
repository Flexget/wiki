---
title: BTN
description: Search BTN with FlexGet.
---

# BTN

Searches BTN (broadcasthe.net), a private torrent site for TV shows. You need an account.

```yaml
from:
  - btn: YOUR_API_KEY
```

You find the API key on BTN, where you edit your profile. The site allows 150 searches an hour, so don't run the task too often.

## Options

```yaml
from:
  - btn:
      api_key: YOUR_API_KEY
      origin: [Scene, Internal]
```

<!-- plugin: btn -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `api_key` | text | **required** | Your API key. |
| `append_quality` | `yes`, `no` |  | Add the quality to the title of each result. On if left out. |
| `origin` | `None`, `Scene`, `P2P`, `User`, `Mixed`, `Internal` |  | Only find releases with one of these origins. |

<!-- /plugin -->

Some releases, mostly anime, don't have the quality in their name. FlexGet therefore adds it to the title, which means that others have it twice. Turn this off with `append_quality: no`.
