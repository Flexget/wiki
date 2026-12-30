---
title: Skip episodes you already have
description: Stop FlexGet from downloading episodes that are already in your library.
---

# Skip episodes you already have

FlexGet remembers what it has downloaded, but it doesn't know about files you got some other way. There are two ways to tell it.

## Check the library every time

[`exists_series`](../Plugins/exists_series.md) looks for the episode in your library before downloading it. This is the simplest way, and fine with a feed:

```yaml title="config.yml"
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
      - Another Good Show
    exists_series: /media/tv/
    transmission:
      host: localhost
      port: 9091
      path: "/media/tv/{{ series_name }}/Season {{ series_season|pad(2) }}/"
```

## Import the library once

If you [search for missing episodes](Search-Series.md), FlexGet has to know what you have before it searches. Import the library with a task of its own:

```yaml title="config.yml"
templates:
  my-series:
    series:
      - My Favorite Show
      - Another Good Show

tasks:
  import-library:
    manual: yes
    template: my-series
    filesystem:
      path: /media/tv/
      recursive: yes
      regexp: '.*\.(avi|mkv|mp4)$'

  search-tv:
    template: my-series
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

Run the import once, before the other task:

```bash
flexget execute --tasks import-library --learn
flexget series list
```

- [`template`](../Plugins/template.md) gives both tasks the same series.
- [`manual`](../Plugins/manual.md) means that the import only runs when you ask for it by name.
- `--learn` remembers the episodes without doing anything else.

File names must contain the name of the series and the episode number, as in `My Favorite Show S01E02.mkv`.
