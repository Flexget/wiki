---
title: Download anything by name
description: Download everything in a feed whose title matches a pattern.
---

# Download anything by name

Downloads whatever has a matching title. Use it for things that aren't series or movies, such as magazines, podcasts or Linux images.

```yaml title="config.yml"
tasks:
  linux:
    rss: http://example.com/linux.xml
    regexp:
      accept:
        - debian.*amd64.*netinst
        - ubuntu.*desktop
      reject:
        - beta
        - \brc\d
    download: /home/me/watch/
```

- [`regexp`](../Plugins/regexp.md) takes regular expressions, and doesn't care about upper and lower case. `.*` stands for any text, `\b` for the edge of a word and `\d` for a digit. Rejecting always wins.
- [`download`](../Plugins/download.md) saves the file that the feed links to. To add torrents to a client instead, [replace it](../Examples.md#use-another-download-client).

## Download everything

If you want all of a feed, such as your bookmarks on a site, accept everything:

```yaml title="config.yml"
tasks:
  bookmarks:
    rss: http://example.com/my-bookmarks.xml
    accept_all: yes
    download: /home/me/watch/
```

Each entry is still downloaded only once.
