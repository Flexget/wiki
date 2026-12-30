---
title: Publish an RSS feed
description: Filter a feed with FlexGet and publish the result as a new RSS feed.
---

# Publish an RSS feed

Writes what FlexGet accepted to a new RSS feed, instead of downloading it. This is useful if another program does the downloading, or if you only want a feed with less noise.

```yaml title="config.yml"
tasks:
  filtered-feed:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
      - Another Good Show
    make_rss:
      file: /var/www/html/flexget.xml
      rsstitle: My series
      days: 14
      items: 50
```

- [`series`](../Plugins/series.md) picks the entries. Any other filter works too.
- [`make_rss`](../Plugins/make_rss.md) writes the feed. It keeps up to 50 entries from the last 14 days.

FlexGet only writes the file. To read the feed from another computer, save it in a directory that a web server publishes.
