---
title: Newznab
description: Search Usenet indexers with FlexGet.
---

# Newznab

Nearly all Usenet indexers support Newznab, so this plugin works with most of them.

```yaml
from:
  - newznab:
      website: https://indexer.example.com
      apikey: YOUR_API_KEY
      category: tvsearch
```

You find the API key on your account page of the indexer.

## Options

<!-- plugin: newznab -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `category` | `movie`, `tvsearch`, `tv`, `music`, `book`, `all` | **required** | What to search for, see below. |
| `url` | URL |  | Complete address of the API, with the API key and other settings in it. Replaces `website` and `apikey`. |
| `website` | URL |  | Address of the indexer. |
| `apikey` | text |  | Your API key. |

<!-- /plugin -->

Give either `website` or `url`.

## Categories

- `tvsearch`, or `tv` for short, needs entries with a season and an episode number, for example from [`next_series_episodes`](../Plugins/next_series_episodes.md).
- `movie` needs entries with an IMDb ID, for example from [`trakt_list`](../Plugins/List/trakt_list.md).
- `all` searches for the title.
- `music` and `book` are accepted, but don't find anything yet.

For a complete configuration, see [Search for missing episodes](../Examples/Search-Series.md).
