---
title: Search for missing episodes
description: Search torrent or Usenet indexers for the next episode of each series.
---

# Search for missing episodes

Feeds only contain recent releases. This example works out which episode you need next, and searches for it.

=== "Torrents"

    ```yaml title="config.yml"
    tasks:
      search-tv:
        series:
          - My Favorite Show:
              begin: S01E01
              quality: 720p+
          - Another Good Show:
              begin: S03E01
        discover:
          what:
            - next_series_episodes: yes
          from:
            - torznab:
                url: http://localhost:9117/api/v2.0/indexers/all/results/torznab/
                apikey: YOUR_API_KEY
                searcher: tvsearch
          interval: 12 hours
        transmission:
          host: localhost
          port: 9091
          path: "/media/tv/{{ series_name }}/Season {{ series_season|pad(2) }}/"
    ```

    `torznab` searches through an indexer manager such as Jackett or Prowlarr. The address above is Jackett's.

=== "Usenet"

    ```yaml title="config.yml"
    tasks:
      search-tv:
        series:
          - My Favorite Show:
              begin: S01E01
              quality: 720p+
          - Another Good Show:
              begin: S03E01
        discover:
          what:
            - next_series_episodes: yes
          from:
            - newznab:
                website: https://indexer.example.com
                apikey: YOUR_API_KEY
                category: tvsearch
          interval: 12 hours
        sabnzbd:
          url: http://localhost:8080/api?
          key: YOUR_API_KEY
          category: tv
    ```

    `newznab` works with most Usenet indexers.

- [`next_series_episodes`](../Plugins/next_series_episodes.md) creates an entry for the next episode of each series.
- [`begin`](../Plugins/series/begin.md) says where to start. FlexGet can't know which episode is next until it has seen one.
- [`discover`](../Plugins/discover.md) searches for those entries. It searches for each one at most once per `interval`, however often the task runs, which keeps the load on the site reasonable.
- [`series`](../Plugins/series.md) accepts the results that match.

There are many other [sites to search](../Searches.md).

## Fill gaps too

To also look for episodes missing from between the ones you have, replace the `what` part:

```yaml
what:
  - next_series_episodes:
      backfill: yes
```

First make sure FlexGet [knows which episodes you have](Existing-Episodes.md), or it downloads them again.
