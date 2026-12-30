---
title: magnets
---

# Magnets

This plugin will remove any magnet links from the entry urls list, and reject any entries that only have magnet links. 

Since [torrent_cache](torrent_cache.md) is a built-in plugin, this will mean that most entries fall back to a torrent cache link rather than being rejected. 

This is useful if you are using the [download](download.md) plugin as output, or if you are using the 
[content_filter](content_filter.md) or [content_size](content_size.md) plugins, which cannot get the required information from magnets.

### Usage

```
magnets: no
```
