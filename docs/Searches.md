---
title: Search plugins
description: The sites and services FlexGet can search.
---

# Search plugins

Search plugins look for something on a site. You can't use them on their own, they are options of two other plugins:

- [`discover`](Plugins/discover.md) searches for things you want, such as the next episode of a series. This is what you usually need.
- [`urlrewrite_search`](Plugins/urlrewrite_search.md) searches for a download link for entries that don't have one.

```yaml
tasks:
  search-tv:
    series:
      - My Favorite Show:
          begin: S01E01
    discover:
      what:
        - next_series_episodes: yes
      from:
        - limetorrents:
            category: tv
        - piratebay: yes
    download: ~/torrents
```

The pages below only show the `from:` part. You can list several plugins there. For complete configurations, see [Search for missing episodes](Examples/Search-Series.md) and [Download your watchlist](Examples/Movie-Watchlist.md).

## Any site

These work with many sites, and are the best place to start.

| Plugin | Searches |
| --- | --- |
| [torznab](Searches/torznab.md) | Torrent sites, through Jackett or Prowlarr |
| [newznab](Searches/newznab.md) | Usenet indexers |
| [search_rss](Searches/search_rss.md) | Sites that offer search results as a feed |
| [gazelle](Searches/gazelle.md) | Torrent sites that run on Gazelle |
| [botarr_search](Searches/botarr_search.md) | XDCC packs on IRC, through Botarr |

## Public sites

| Plugin | Searches |
| --- | --- |
| [eztv](Plugins/eztv.md) | EZTV, for TV shows |
| [limetorrents](Searches/limetorrents.md) | LimeTorrents |
| [nyaa](Searches/nyaa.md) | Nyaa, for anime |
| [piratebay](Searches/piratebay.md) | The Pirate Bay |
| [uindex](Searches/uindex.md) | UIndex |
| [yts](Searches/yts.md) | YTS, for movies |

## Private sites

You need an account for these.

| Plugin | Searches |
| --- | --- |
| [alpharatio](Searches/alpharatio.md) | AlphaRatio |
| [btn](Searches/btn.md) | BTN, for TV shows |
| [filelist_api](Searches/filelist_api.md) | FileList |
| [hebits](Searches/hebits.md) | HeBits |
| [iptorrents](Searches/iptorrents.md) | IPTorrents |
| [ncore](Searches/ncore.md) | nCore |
| [passthepopcorn](Searches/passthepopcorn.md) | PassThePopcorn, for movies |
| [redacted](Searches/gazelle.md#redacted) | Redacted, for music |
| [torrentday](Searches/torrentday.md) | TorrentDay |
| [torrentleech](Searches/torrentleech.md) | TorrentLeech |

## Your own data

| Plugin | Searches |
| --- | --- |
| [entry_list](Plugins/List/entry_list.md) | An entry list |
| [flexget_archive](Searches/flexget_archive.md) | Entries saved by the `archive` plugin |
| [from_emby](Plugins/from_emby.md) | An Emby server |

To see the plugins of the version you have installed, run `flexget plugins --interface search`.

## Find your cookies

Some private sites need values from the cookies your browser gets when you log in:

1. Log in to the site in your browser.
2. Press F12 to open the developer tools.
3. Open **Application** in Chrome or Edge, or **Storage** in Firefox.
4. Under **Cookies**, choose the site, and copy the values you need.

Anyone who has these values can use your account, so keep them as safe as a password. They stop working when you log out.

## No longer working

FlexGet still has these plugins, but they don't find anything:

| Plugin | Reason |
| --- | --- |
| `1337x` | Searching is broken in FlexGet 3.24. The site itself works, use it through `torznab`. |
| `solidtorrents` | The site has moved to Bitsearch, which did not answer in December 2026. |
| `morethantv` | The address FlexGet uses no longer exists. |
| `argenteam`, `awesomehd`, `cpasbien`, `horriblesubs`, `notwhatcd`, `torrentz` | The site has closed. |

The plugins `descargas2020`, `divxatope`, `filelist`, `fuzer`, `ptn` and `torrent411` were removed from FlexGet. For FileList, use [`filelist_api`](Searches/filelist_api.md).
