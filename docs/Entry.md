---
title: Entries
description: What an entry is, how it is accepted or rejected, and the fields it can have.
---

# Entries

An entry is one item that an input plugin found, such as a release in an RSS feed. Every entry has at least a `title` and a `url`:

| Field | Example |
| --- | --- |
| `title` | `Linux Mint 22 Cinnamon` |
| `url` | `http://example.com/linuxmint-22-cinnamon-64bit.iso.torrent` |

Other plugins add more [fields](#known-fields), which you can use in [templates](Jinja.md) and conditions.

## Accepting and rejecting

Every entry starts as undecided. Filters then change its state:

| State | Meaning |
| --- | --- |
| **Undecided** | No plugin has made a decision. Nothing happens to the entry. |
| **Accepted** | A plugin wants the entry. Output plugins will handle it, unless another plugin rejects it. |
| **Rejected** | A plugin refused the entry. This is final, and other plugins can't accept it. |
| **Failed** | The entry was accepted, but something went wrong while handling it. |

Rejecting always wins over accepting. Take this filter:

```yaml
regexp:
  accept:
    - Something
  reject:
    - CAM
```

| Title | Result |
| --- | --- |
| `Something.XviD` | Accepted |
| `Something.CAM.XviD` | Rejected, even though it also matches `Something` |
| `Example.XviD` | Undecided, so it isn't downloaded |

## See the fields of your entries

Which fields exist depends on the plugins in your task. This shows them all, with their values:

```bash
flexget --test execute --tasks TASK --dump eval
```

Without `eval`, some fields are shown as `LazyField`. Their value is only looked up when something uses it, which avoids unnecessary requests to other sites. You can use them like any other field.

## Known fields

These are the most common fields. The list isn't complete, and an entry only has the ones that its plugins could find.

### General

| Field | Added by | Contents |
| --- | --- | --- |
| `task` | Always | Name of the task |
| `quality` | Always | Detected [quality](Qualities.md), such as `720p hdtv` |
| `description` | [rss](Plugins/rss.md) | Description of the item |
| `rss_pubdate` | [rss](Plugins/rss.md) | When the item was published |
| `content_size` | Several plugins | Size of the content in bytes |
| `path` | Several plugins | Where the content should be saved |
| `movie_name`, `movie_year` | Movie lookup plugins | Name and release year of the movie |
| `torrent_seeds`, `torrent_leeches` | Some search plugins | Number of seeders and leechers |
| `torrent_availability` | Some search plugins | Score calculated from seeders and leechers, for sorting |
| `subtitles` | [check_subtitles](Plugins/check_subtitles.md) | Languages of the subtitles found for a local file |

### Series

Added by [series](Plugins/series.md) and [metainfo_series](Plugins/metainfo_series.md).

| Field | Contents |
| --- | --- |
| `series_name` | Series name |
| `series_season` | Season number |
| `series_episode` | Episode number |
| `series_id` | Episode identifier, such as `S01E02` or `2009-12-01` |
| `series_date` | Date of the episode, only for series identified by date |
| `proper` | Whether this is a proper or repack release |

### Local files

Added by [filesystem](Plugins/filesystem.md).

| Field | Contents |
| --- | --- |
| `atime` | When the file was last accessed |
| `mtime` | When the file was last modified |
| `ctime` | When the file was created on Windows, or its metadata changed on other systems |
| `location` | Path of the file |

### IMDb

Added by [imdb_lookup](Plugins/imdb_lookup.md).

| Field | Contents |
| --- | --- |
| `imdb_url` | IMDb address |
| `imdb_id` | IMDb identifier |
| `imdb_name` | IMDb name |
| `imdb_original_name` | IMDb original name |
| `imdb_year` | IMDb year |
| `imdb_score` | IMDb score |
| `imdb_votes` | IMDb votes |
| `imdb_genres` | List of IMDb genres |
| `imdb_languages` | List of IMDb languages |
| `imdb_photo` | Address of the poster image |
| `imdb_plot_outline` | Plot outline |
| `imdb_actors` | Actors, as a dictionary of IMDb id and name |
| `imdb_directors` | Directors, as a dictionary of IMDb id and name |
| `imdb_writers` | Writers, as a dictionary of IMDb id and name |
| `movie_name` | Movie title |
| `movie_year` | Movie release year |

### TheTVDB

Added by [thetvdb_lookup](Plugins/thetvdb_lookup.md).

| Field | Contents |
| --- | --- |
| `tvdb_series_name` | Series name provided by TheTVDB |
| `tvdb_rating` | Series rating |
| `tvdb_status` | Series status, such as Continuing or Ended |
| `tvdb_runtime` | Series runtime in minutes |
| `tvdb_first_air_date` | When the series premiered |
| `tvdb_air_time` | Series air time |
| `tvdb_content_rating` | Series content rating |
| `tvdb_genres` | Series genres |
| `tvdb_network` | Series network |
| `tvdb_banner` | Series banner address |
| `tvdb_airs_day_of_week` | Weekday the series airs on |
| `tvdb_actors` | List of series actors |
| `tvdb_language` | Series language, such as en |
| `imdb_url` | IMDb address |
| `zap2it_id` | Zap2it identifier |
| `tvdb_ep_name` | Episode name |
| `tvdb_ep_overview` | Episode plot |
| `tvdb_ep_directors` | List of episode directors |
| `tvdb_ep_air_date` | Episode air date |
| `tvdb_ep_rating` | Episode rating |
| `tvdb_ep_image` | Episode image address |
| `tvdb_ep_id` | Episode identifier, such as `S01E02` |
| `tvdb_season` | Episode season |
| `tvdb_episode` | Episode number |

### Trakt

Added by [trakt_lookup](Plugins/trakt_lookup.md).

| Field | Contents |
| --- | --- |
| `trakt_series_name` | Series name provided by Trakt |
| `trakt_series_runtime` | Series runtime in minutes |
| `trakt_series_first_aired` | When the series premiered |
| `trakt_series_air_time` | Time the series ran |
| `trakt_series_content_rating` | Content rating, such as TV-14 |
| `trakt_genres` | Genres |
| `trakt_series_network` | Series network |
| `trakt_actors` | Actors |
| `trakt_series_country` | Production country |
| `trakt_series_year` | Series release year |
| `trakt_series_status` | Series status(ex: Airing) |
| `trakt_series_overview` | Series overview |
| `trakt_ep_name` | Episode name |
| `trakt_ep_first_aired` | When the episode aired |
| `trakt_ep_overview` | Episode overview |
| `trakt_season` | Episode season |
| `trakt_episode` | Episode Number |
| `trakt_ep_id` | Episode identifier, such as `S01E01` |
| `trakt_ep_tvdb_id` | TVDB ID of episode |

### TVmaze

Added by [tvmaze_lookup](Plugins/tvmaze_lookup.md).

| Field | Contents |
| --- | --- |
| `tvmaze_series_weight` | Series popularity |
| `tvmaze_series_update_date` | When series was last updated |
| `tvmaze_series_webchannel` | Series web channel (Netflix, Amazon, etc..) |
| `tvmaze_series_show_type` | Series type (scripted, reality, etc..) |
| `tvmaze_series_episodes` | List of episodes |
| `tvmaze_series_id` | Series ID provided by TVMaze |
| `tvmaze_series_show_id` | Series ID provided by TVMaze |
| `tvmaze_series_name` | Series name provided by TVMaze |
| `tvmaze_series_year` | Series year |
| `tvmaze_series_rating` | Series rating |
| `tvmaze_series_status` | Series status(Continuing or Ended) |
| `tvmaze_series_summary` | Series summary |
| `tvmaze_series_runtime` | Series runtime (in minutes) |
| `tvmaze_series_premiered` | Series premier date |
| `tvmaze_genres` | Series genres (list) |
| `tvmaze_series_network` | Series network |
| `tvmaze_series_url` | Series address |
| `tvmaze_series_original_image` | Series image address (large) |
| `tvmaze_series_medium_image` | Series image address (medium) |
| `tvmaze_series_airdays` | Series airs day of the week |
| `tvmaze_series_language` | Series language(en, fr, etc.) |
| `tvmaze_series_tvrage` | tvrage ID as provided by TVMaze |
| `tvmaze_episode_name` | Episode name |
| `tvmaze_episode_airdate` | Episode air date |
| `tvmaze_episode_runtime` | Episode runtime (in minutes) |
| `tvmaze_episode_url` | Episode address |
| `tvmaze_episode_original_image` | Episode image address (large) |
| `tvmaze_episode_medium_image` | Episode image address (medium) |
| `tvmaze_episode_season` | Season number of this episode |
| `tvmaze_episode_number` | Episode number |
| `tvmaze_episode_id` | Episode's TVMaze ID |
| `tvmaze_episode_airstamp` | Date and Time Episode aired |

### Plex

Added by [plex](Plugins/plex.md).

| Field | Contents |
| --- | --- |
| `plex_server` | If set, PMS hostname. Otherwise PMS IP |
| `plex_port` | PMS port |
| `plex_section` | Section number |
| `plex_section_name` | Section name |
| `plex_path` | Entry path on PMS |
| `plex_duration` | Entry length in seconds |
| `plex_thumb` | Episode thumbnail, series only |
| `plex_art` | Series or movie art as configured in PMS |
| `plex_cover` | Series cover for series, movie cover for movies |
| `plex_season_cover` | Season cover, series only. If used in movies, movie cover will be set |
| `plex_title` | Episode name as indexed on PMS |
| `plex_summary` | Entry summary |
| `plex_status` | Entry status: seen, inprogress or unwatched |
| `plex_url` | Original Plex address |
| `plex_userrating` | Rating given by the user. From 1 to 10 |
| `plex_key` | Internal Plex identifier |
