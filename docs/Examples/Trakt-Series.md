---
title: Follow series from Trakt
description: Manage the series you follow on trakt.tv instead of in the FlexGet configuration.
---

# Follow series from Trakt

Reads your series from a list on [trakt.tv](https://trakt.tv), and searches for their episodes. To follow a new series, add it to the list. The configuration stays as it is.

First create a list on Trakt, for example `following`. Then [connect FlexGet to your account](../CLI/trakt.md):

```bash
flexget trakt auth myaccount
```

```yaml title="config.yml"
tasks:
  trakt-tv:
    configure_series:
      from:
        trakt_list:
          account: myaccount
          list: following
          type: shows
          strip_dates: yes
      settings:
        quality: 720p+
        identified_by: ep
    discover:
      what:
        - next_series_episodes:
            from_start: yes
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

- [`configure_series`](../Plugins/configure_series.md) sets up the [`series`](../Plugins/series.md) plugin from the list. Everything in `settings` applies to all of them.
- [`from_start`](../Plugins/next_series_episodes.md) starts new series from the first episode, and needs `identified_by: ep`.
- The rest works as in [Search for missing episodes](Search-Series.md).

Don't use your Trakt watchlist for this, because Trakt removes a series from it once you start watching.

To start a series from a later episode, run [`flexget series begin`](../CLI/series.md) once:

```bash
flexget series begin "My Favorite Show" S04E01
```

## Read a feed instead of searching

Replace all of `discover` with a feed. This finds new episodes only:

```yaml
rss: http://example.com/tv.xml
```
