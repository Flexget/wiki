---
title: Download series from a feed
description: Download new episodes of chosen series from an RSS feed and save each season in its own directory.
---

# Download series from a feed

Downloads new episodes of the series you list and saves each season in its own directory.

```yaml title="config.yml"
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
      - Another Good Show:
          quality: 1080p
    transmission:
      host: localhost
      port: 9091
      path: "/media/tv/{{ series_name }}/Season {{ series_season|pad(2) }}/"
```

- [`rss`](../Plugins/rss.md) reads the feed. To read several, use [`inputs`](../Plugins/inputs.md).
- [`series`](../Plugins/series.md) recognizes the episodes, and accepts each one only once. The second series is only accepted in [1080p](../Qualities.md).
- [`transmission`](../Plugins/transmission.md) adds the torrent. The [template](../Jinja.md) in `path` becomes, for example, `/media/tv/My Favorite Show/Season 02/`.

## Use the same settings for many series

Put the series in groups, and give each group its settings:

```yaml title="config.yml"
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      settings:
        good quality:
          target: 1080p
          timeframe: 12 hours
          quality: 720p+
        any quality:
          propers: no
      good quality:
        - My Favorite Show
        - Another Good Show
      any quality:
        - Some Talk Show
    transmission:
      host: localhost
      port: 9091
      path: "/media/tv/{{ series_name }}/Season {{ series_season|pad(2) }}/"
```

You choose the group names. Here the first group waits up to 12 hours for a 1080p release, then takes the best one seen that is at least 720p. The second takes whatever comes first and ignores [propers](../Plugins/series/propers.md).

## If the wrong episodes are accepted

If FlexGet confuses two series with similar names, such as `Some Show` and `Some Show UK`, turn on [`exact`](../Plugins/series/exact.md) for the shorter name:

```yaml
series:
  - Some Show:
      exact: yes
```

To start from a certain episode, use [`begin`](../Plugins/series/begin.md).
