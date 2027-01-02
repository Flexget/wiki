---
title: Torznab
description: Search torrent sites through Jackett, Prowlarr and other Torznab indexers.
---

# Torznab

Torznab is a common way to search torrent sites. Programs such as [Jackett](https://github.com/Jackett/Jackett) and [Prowlarr](https://prowlarr.com/) offer it for hundreds of sites, so this works with many more than FlexGet supports itself.

```yaml
from:
  - torznab:
      url: http://localhost:9117/api/v2.0/indexers/all/results/torznab/
      apikey: YOUR_API_KEY
      searcher: tvsearch
```

This is Jackett's address for all the sites you have added to it. Copy the address and the API key from its dashboard.

## Options

<!-- plugin: torznab -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `apikey` | text |  | Your API key. |
| `categories` | list of number |  | A list of category numbers to search. Not used with `search`. |
| `searcher` | `movie`, `tv`, `tvsearch`, `search` | `search` | What to search for. `tv` is the same as `tvsearch`. |
| `url` | URL | **required** | Address of the indexer. Without `/api` at the end, FlexGet adds that. |
| `timeout` | time, such as `30 seconds` |  | How long to wait for an answer. |
| `normalize` | `none`, `unicode`, `scene` | `none` | How to clean up special characters in the search text. |

<!-- /plugin -->

`movie` and `tvsearch` can search by IDs, such as the IMDb ID, and by season and episode, if the indexer supports that. They are more exact than `search`, which only looks for the title. If the indexer doesn't have them, FlexGet uses `search`.

Some indexers find nothing when the title has accents or punctuation. For those, set `normalize`:

- `none` sends the title as it is.
- `unicode` keeps accents, but sends each accented letter as a single character (Unicode NFC).
- `scene` turns accented letters into plain ones and removes everything except letters, numbers, spaces and `-._()`. `Café Zorblatt: Reborn!` becomes `Cafe Zorblatt Reborn`.

To see what an indexer supports, and the numbers of its categories, use [`flexget torznab`](../CLI/torznab.md).

## Examples

- [Search for missing episodes](../Examples/Search-Series.md)
- [Download your watchlist](../Examples/Movie-Watchlist.md)

Search only for TV shows in HD:

```yaml
from:
  - torznab:
      url: http://localhost:9117/api/v2.0/indexers/all/results/torznab/
      apikey: YOUR_API_KEY
      searcher: tvsearch
      categories: [5040]
```
