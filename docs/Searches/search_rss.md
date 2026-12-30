---
title: Search with RSS
description: Search any site that offers search results as a feed.
---

# Search with RSS

Many sites offer search results as an RSS feed. `search_rss` can search all of them, without a plugin for the site.

Search on the site, copy the address of the feed, and put `{{search_term}}` where the words you searched for are:

```yaml
from:
  - search_rss: "https://example.com/rss?q={{search_term}}"
```

FlexGet replaces it with the title of each entry, encoded for use in an address. You can use [filters](../Jinja.md) on it as in any template.

## Options

All options of the [`rss`](../Plugins/rss.md) plugin work here too:

```yaml
from:
  - search_rss:
      url: "https://example.com/rss?q={{search_term}}"
      link: [link, magneturi]
```
