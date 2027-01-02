---
title: List
---

# Managed List Plugins

Managed list plugins are a class of plugin which work as input plugins, but can also be used in other contexts to edit the list or act certain way based on the list content.

### Operating with lists

| Plugin name | Description |
| --- | --- |
| [list_add](List/list_add.md) | Use this plugin to add accepted entries to a list plugin. |
| [list_remove](List/list_remove.md) | Use this plugin to remove accepted entries from a list plugin. |
| [list_match ](List/list_match.md) | Use this plugin to filter entries based on the contents of a list. |
| [list_clear](List/list_clear.md) | Use this plugin to clear all items from a list plugin. |

| Plugin name | Description |
| --- | --- |
| [couchpotato_list](List/couchpotato_list.md) | Use or add entries from one of your couchpotato watch list. |
| [emby_list](emby_list.md) | Allows list management in emby server |
| [entry_list](List/entry_list.md) | Use or add entries to a custom made entry list. |
| [floppy_list](List/floppy_list.md) | Use or add entries from the lists and collection of a Floppy server. |
| [imdb_list](List/imdb_list.md) | Use or add entries from one of your IMDB lists. |
| [movie_list](List/movie_list.md) | Use or add entries to a custom made movie list. |
| [ombi_list](List/ombi_list.md) | Use or add entries from ombi. |
| [pending_list](List/pending_list.md) | Manually approve entries to be accepted |
| [plex_watchlist](List/plex_watchlist.md) | Use or add entries from plex |
| [radarr_list](List/radarr_list.md) | Use or add entries from Radarr. |
| [regexp_list](List/regexp_list.md) | Use or add entries to a custom made regexp list. |
| [series_list](List/series_list.md) | Use or add entries to a custom made series list. |
| [sonarr_list](List/sonarr_list.md) | Use or add entries from Sonarr shows. |
| [subtitle_list](List/subtitle_list.md) | Use or add entries to a custom made subtitle list. |
| [thetvdb_list ](List/thetvdb_list.md) | Use or add entries from your TheTVDB favorites list. |
| [trakt_list](List/trakt_list.md) | Use or add entries from one of your trakt.tv lists. |

## List action advanced usage

All of the aforementioned list plugins take a list of list plugin in their schema, so all operation can be used on multiple plugins at the same time:

```yaml
trakt_list:
  username: traktusername
  list: watchlist
  type: movies
accept_all: yes
list_add:
  - trakt_list:
      username: a_different_username
      list: watchlist
      type: movies
  - imdb_list:
      login: 'email@123.com'
      password: flexget
      list: watchlist
```

### Developers

Want to create or convert an existing plugin to a managed list plugin? [Read the docs](https://github.com/Flexget/Flexget/blob/develop/docs/develop/list_interface.rst).
