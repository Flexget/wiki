---
title: Discover new series
description: Download the first episode of every new series, filtered by genre.
---

# Discover new series

Downloads the first episode of every new series in a feed, so you can see if you like it. Genres you don't care for are skipped.

```yaml title="config.yml"
tasks:
  new-series:
    rss: http://example.com/tv.xml
    series_premiere:
      quality: 720p+
    tvmaze_lookup: yes
    require_field: tvmaze_genres
    if:
      - "'Children' in tvmaze_genres or 'Sports' in tvmaze_genres": reject
      - tvmaze_series_show_type in ['Reality', 'Talk Show', 'Game Show']: reject
    transmission:
      host: localhost
      port: 9091
      path: "/media/new-series/{{ series_name }}/"
```

- [`series_premiere`](../Plugins/series_premiere.md) accepts the first episode of the first season. It ignores series that you already follow in other tasks.
- [`tvmaze_lookup`](../Plugins/tvmaze_lookup.md) gets details of the series from [TVmaze](https://www.tvmaze.com). You don't need an account.
- [`require_field`](../Plugins/require_field.md) rejects series that TVmaze doesn't know. Remove it to download those too.
- [`if`](../Plugins/if.md) rejects by genre and type.

To keep getting a series you liked, add it to [your series](Series.md).
