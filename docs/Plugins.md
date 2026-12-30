---
title: Plugins
---

# Plugins

Plugins provide most of the functionality in FlexGet. Plugins usually create, manipulate or download **[entries](/Entry)** but they can also change how FlexGet operates. Many plugins can use the **[Jinja2 ](/Jinja)** template system.

Most plugins are enabled by placing a keyword and required settings in a configuration file. All plugins listed below are included in the FlexGet package (with the exception of the third-party plugins section). 

This documentation is meant for the latest released version. If you are upgrading from an older version, see [upgrade actions](UpgradeActions.md) and the [changelog](ChangeLog.md) for help in migrating your configuration file.

## Indentation in examples

All configuration examples are assumed to be placed under the `tasks` (or `templates`) [top-level keys](/Configuration#top-level-keys). If the documentation has this example:

```yaml
series:
  - name
```

In a full configuration, this goes into:

```yaml
tasks:
  task_name:
    rss: http://example.com
    series:
      - name
```

This makes examples more compact and reduces unnecessary boilerplate.

For further help with YAML and indenting, see [configuration](/Configuration).

## Plugin Types

-   [Input](#input)
-   [Filter](#filter)
-   [Output](#output)
-   [Metadata](#metadata)
-   [Modification](#modification)
-   [Daemon](#daemon)
-   [Command Line Interface (CLI)](#command-line-interface)
-   [Third-Party Plugins](#third-party-plugins)

## Input

Produce **[entries](/Entry)** from external source.  
Most requests are cached so there is no penalty for using the same RSS URL multiple times in the configuration, for example.

**Note:** If you are looking for torrent search plugins, refer to [Search Plugins](/Plugins/Searches).

### Raw Input

Input plugins that directly parse data from a source based on its type.

| **Keyword** | **Description** |
| --- | --- |
| [csv](Plugins/csv.md) | Parse any CSV-file |
| [filesystem](Plugins/filesystem.md) | Search through a local directory looking for files as a input.  |
| [html](Plugins/html.md) | Parse any HTML-page. |
| [limit](Plugins/limit.md) | Limit the amount of entries created by another input plugin. |
| [rss](Plugins/rss.md) | Parse RSS-feed. |
| [sftp_list](Plugins/sftp_list.md) | List files from an SFTP server |
| [tail](Plugins/tail.md) | Tail a log file (eg. irc logs) |
| [text](Plugins/text.md) | Parse any text data |
| [regexp_parse](Plugins/regexp_parse.md) | Use regular expressions to parse text from a web resource or file |
| [ftp_list](Plugins/ftp_list.md) | Lists the content of a remote FTP server |

### 3rd party sites input

Input plugins designed to retrieve data from 3rd party web-sites, such as IMDB, trakt & etc.

| Keyword | Description |
| --- | --- |
| [anidb_list](Plugins/anidb_list.md) | Create entries from your AniDB wishlist. |
| [anilist](Plugins/anilist.md) | Create entries from your AniList watchlist. |
| [apple_trailers](Plugins/apple_trailers.md) | Get movie trailers from Apple.com |
| [betaseries_list](Plugins/betaseries_list.md) | Use series you follow on www.betaseries.com as an input |
| [eztv](Plugins/eztv.md) | Use latest entries from EZTV |
| [from_imdb](Plugins/from_imdb.md) | Produce entries based on an IMDB person, company or character  |
| [kitsu](Plugins/kitsu.md) | Produce Entries based on your  [Kitsu.io](http://kitsu.io) libraries. |
| [imdb_list](Plugins/List/imdb_list.md) | Use movies in your IMDb list as an input (eg. watchlist, rating history). [Managed List](Plugins/List.md).<br> **Note:** This plugin does not currently work, look into [`imdb_watchlist`](Plugins/imdb_watchlist.md) |
| [filmweb_watchlist](Plugins/filmweb_watchlist.md) | Use your Filmweb watchlist as an input
| [imdb_watchlist](Plugins/imdb_watchlist.md) |Use you IMDB watchlist as an input|
| [letterboxd](Plugins/letterboxd.md) | Create entries for movies on any public [Letterboxd](http://letterboxd.com) list |
| [my_anime_list](Plugins/my_anime_list.md) | Create entries from MyAnimeList animelist. |
| [myepisodes_list](Plugins/myepisodes_list.md) | Create entries from the shows in your myepisodes.com account. |
| [npo_watchlist](Plugins/npo_watchlist.md) | Create entries for the shows and episodes in your npo.nl account (Dutch public television). |
| [pogcal](Plugins/pogcal.md) | Produce entries for shows marked on your [pogdesign calendar](http://www.pogdesign.co.uk/cat/). |
| [rottentomatoes_list](Plugins/rottentomatoes_list.md) | Use movies from [Rotten Tomatoes](http://www.rottentomatoes.com) lists. |
| [sceper](Plugins/sceper.md) | Parse [http://sceper.ws](http://sceper.ws). |
| [thetvdb_list ](Plugins/List/thetvdb_list.md) | Produce an entry for all shows you have marked as favorites at http://thetvdb.com. [Managed List](Plugins/List.md) |
| [next_trakt_episodes](Plugins/next_trakt_episodes.md) | Create entries for the latest or the next episode to watch or collect by your trakt.tv activity. |
| [trakt_list](Plugins/List/trakt_list.md) | Create entries from one of your trakt.tv lists. [Managed List](Plugins/List.md) |
| [twitterfeed](Plugins/twitterfeed.md) | Create entries from a twitter account. |
| [lostfilm](Plugins/lostfilm.md) | Create entries from lostfilm.tv |

### 3rd party software input

Input plugins designed to retrieve data from 3rd party software, such as Sonarr, couchpotato, deluge & etc.

| Keyword | Description |
| --- | --- |
| [couchpotato_list ](Plugins/List/couchpotato_list.md) | Produce entries from couchpotato wanted movies list. [Managed List](Plugins/List.md) |
| [floppy_list](Plugins/List/floppy_list.md) | Produce entries from the lists and collection of a Floppy server. [Managed List](Plugins/List.md) |
| [from_deluge](Plugins/from_deluge.md) | Use torrents loaded in a Deluge daemon as input. |
| [from_rtorrent](Plugins/rtorrent.md) | Use torrents loaded in a rTorrent as input. |
| [from_transmission](Plugins/from_transmission.md) | Use torrents loaded in Transmission as input. |
| [from_qbittorrent](Plugins/from_qbittorrent.md) | Use torrents loaded in QBittorrent as input. |
| [ombi_list](Plugins/List/ombi_list.md) | Add or remove entries from ombi. |
| [plex](Plugins/plex.md) | Produce entries for shows present in a [Plex Media Server](http://www.plexapp.com) section. |
| [plex_watchlist](Plugins/List/plex_watchlist.md) | Plex watchlist [Managed List](Plugins/List.md) |
| [radarr_list](Plugins/List/radarr_list.md) | Produce entries from or to radarr_list. [Managed List](Plugins/List.md) |
| [sickbeard](Plugins/sickbeard.md) | Produce entries from Sickbeard's show list |
| [sonarr_list](Plugins/List/sonarr_list.md) | Produce entries from Sonarr's show list. [Managed List](Plugins/List.md) |
| [next_sonarr_episodes](Plugins/next_sonarr_episodes.md) | Produce entries for missing episodes from Sonarr |
| [medusa](Plugins/Medusa.md) |  Produce entries from Medusa's show list |

### Internal Input

Input plugins that will generate entries based on preexisting data in FlexGet.

| Keyword | Description |
| --- | --- |
| [configure_series](Plugins/configure_series.md) | Configures the series plugin with all the shows given by any input plugin (eg. filesystem, rss).  |
| [discover](Plugins/discover.md) | Produce entries from search results. |
| [from_digest](Plugins/from_digest.md) | Outputs entries which have been collected by the [digest](Plugins/digest.md) plugin. |
| [from_task](Plugins/from_task.md) | Runs another task and outputs accepted entries from that task. |
| [next_series_episodes](Plugins/next_series_episodes.md) | Emits the next episode needed for each series configured in the series plugin. Useful for example with [discover](Plugins/discover.md). |
| [next_series_seasons](Plugins/next_series_seasons.md) | Emits the next season needed for each series configured in the series plugin. Useful for example with [discover](Plugins/discover.md). |
| [inputs](Plugins/inputs.md) | Configure the same input plugin multiple times in one task. |
| [entry_list](Plugins/List/entry_list.md) | Use or add entries to a custom made entry list. [Managed List](Plugins/List.md) |
| [movie_list](Plugins/List/movie_list.md) | Use or add entries to a custom made movie list. [Managed List](Plugins/List.md) |
| [subtitle_list](Plugins/List/subtitle_list.md) | Use or add entries to a custom made subtitle list. [Managed List](Plugins/List.md) |
| [pending_list](Plugins/List/pending_list.md) | Manually approve entries. [Managed List](Plugins/List.md) |

## Filter

Reject or Accept **[entries](/Entry)** based on given rules. A single task may have any number of filters.  
If you plan to use multiple filters per task, you should look at **[filtering operations](/Filtering)** to understand how they work.

### Content based filters

Filters based on the nature of the input content (such as movie, series, series premiere & etc.)

| **Keyword** | **Description** |
| --- | --- |
| [all_series](Plugins/all_series.md) | Accepts any entry that appears to be an episode of a series. |
| [proper_movies](Plugins/proper_movies.md) | Keep track of downloaded movies and force re-download proper versions. |
| [series](Plugins/series.md) | Accept TV-series episodes. Quality and episode number aware. |
| [series_premiere](Plugins/series_premiere.md) | Accept any entry that appears to be the first episode of a series. |
| [list_match ](Plugins/List/list_match.md) | Use this plugin to filter entries based on another list plugin. |

### Metadata filters

Filters based on content's metadata such as size and quality

| **Keyword** | **Description** |
| --- | --- |
| [best_quality](Plugins/best_quality.md) | Group entries by identifier and accept/reject best/worse qualities within these groups. |
| [content_size](Plugins/content_size.md) | Reject torrents and nzb's that do not meet size requirements. |
| [quality](Plugins/quality.md) | Reject entries not of the specified quality. |

### FlexGet internal filters

Filters based on preexisting data or operations within FlexGet

| **Keyword** | **Description** |
| --- | --- |
| [upgrade](Plugins/upgrade.md) | Accept/Reject better qualities of an entry (tracked by a unique identifier) |
| [timeframe](Plugins/timeframe.md) | Timeframe in which FlexGet waits for the chosen quality. |
| [duplicates](Plugins/duplicates.md) | Perform action based on duplicate entries by a field. |
| [limit_new](Plugins/limit_new.md) | Allow only given number of entries to pass per execution. |
| [only_new](Plugins/only_new.md) | Causes all entries that were in the task on the previous run to be rejected at the input phase. |
| [require_field](Plugins/require_field.md) | Reject entries that do not have the specified fields. |
| [seen_movies](Plugins/seen_movies.md) | Rejects already downloaded movies (detected by imdb-link). |
| [seen](Plugins/seen.md) | Reject already downloaded entries. [Builtin](/Builtin) |

### Torrent specific filters

Filters based specifically for torrents

| **Keyword** | **Description** |
| --- | --- |
| [content_filter](Plugins/content_filter.md) | Reject based on filenames within torrents. |
| [magnets](Plugins/magnets.md) | Rejects entries with only magnet links. |
| [private_torrents](Plugins/private_torrents.md) | Reject private or public torrents. |
| [seen_info_hash](Plugins/seen_info_hash.md) | Rejects already downloaded torrents (detected by torrent info hash). [Builtin](/Builtin) |
| [torrent_alive](Plugins/torrent_alive.md) | Reject any torrents that do not have an active tracker with seeds. |

### Logical and operational filters

Filters that will accept/reject entries based on logical statements or simple file operations

| **Keyword** | **Description** |
| --- | --- |
| [accept_all](Plugins/accept_all.md) | Accept all entries. |
| [age](Plugins/age.md) | Reject, Accept entries based on age by looking at a date in a specified entry field. |
| [archives](Plugins/archives.md) | Accept, reject entries based on if they're valid ZIP/RAR archives. |
| [crossmatch](Plugins/crossmatch.md) | Accept/reject based on other inputs (eg. imdb_list watchlist, ratings history). |
| [exists](Plugins/exists.md) | Reject entries based on existing files in filesystem. |
| [exists_movie](Plugins/exists_movie.md) | Reject entries based on existing movies in filesystem. |
| [exists_series](Plugins/exists_series.md) | Reject entries based on existing series in filesystem. |
| [if](Plugins/if.md) | Filter based on simple python statements. |
| [regexp](Plugins/regexp.md) | Reject, Accept entries by using regular expression. |

### 3rd party sites filters

Filters based on data retrieved from 3rd party sites

| **Keyword** | **Description** |
| --- | --- |
| [imdb](Plugins/imdb.md) | Accept movie entries based on imdb details. |
| [rottentomatoes](Plugins/rottentomatoes.md) | Accept movie entries based on Rotten Tomatoes details. |

## Output

Execute operation(s) on accepted entries.

### 3rd party software output

Send accepted entries to 3rd party software, usually downloaders.

| **Keyword** | **Description** |
| --- | --- |
| [aria2](Plugins/aria2.md) | Pass URIs to be downloaded to the aria2 downloader. |
| [deluge](Plugins/deluge.md) | Pass torrents directly to deluge bittorrent client, supporting magnet links. |
| [nzbget](Plugins/nzbget.md) | Download nzbs with nzbget. |
| [periscope](Plugins/periscope.md) | Download subtitles with Periscope. |
| [pyload](Plugins/pyload.md) | http://pyload.net/. |
| [qbittorrent](Plugins/qbittorrent.md) | Pass torrents directly to the qBittorrent client, supporting magnet links. |
| [rtorrent](Plugins/rtorrent.md) | Pass torrents directly to rtorrent |
| [rtorrent_magnet](Plugins/rtorrent_magnet.md) | Handles magnet URI's and produces rTorrent compatible torrent files (0.8.9+) |
| [sabnzbd](Plugins/sabnzbd.md) | Download nzbs with SABnzbd. |
| [subliminal](Plugins/subliminal.md) | Download subtitles with Subliminal. |
| [transmission](Plugins/transmission.md) | Pass torrents directly to transmission, supporting magnet links. |
| [utorrent](Plugins/utorrent.md) | Pass torrents directly to uTorrent. |

### 3rd party sites output

Send accepted entries to 3rd party sites, usually for tracking purposes. 

| **Keyword** | **Description** |
| --- | --- |
| [myepisodes](Plugins/myepisodes.md) | Mark accepted episodes as acquired on MyEpisodes. |
| [pogcal_acquired](Plugins/pogcal_acquired.md) | Mark accepted episodes on [pogdesign TV calendar](http://pogdesign.co.uk/cat) |
| [kodi_library](Plugins/kodi_library.md) | Send clean/scan requests to a remote/local Kodi server. |

### Notifier services output

Send accepted entries to notification services. More details [here](Plugins/Notifiers.md).

| **Keyword** | **Description** |
| --- | --- |
| [email](Plugins/Notifiers/email.md) | Send an email message |
| [gotify](Plugins/Notifiers/gotify.md) | Send a [Gotify](https://gotify.net) notification |
| [join](Plugins/Notifiers/join.md) | Send a [Join](https://joaoapps.com/join/) notification |
| [notifymyandroid](Plugins/Notifiers/notifymyandroid.md) | Send a [NMA](http://www.notifymyandroid.com/) notification |
| [mqtt](Plugins/Notifiers/mqtt.md) | Send MQTT notification |
| [matrix](Plugins/Notifiers/matrix.md) | Send [matrix](https://matrix.org) notification |
| [prowl](Plugins/Notifiers/prowl.md) | Send a [Prowl](https://www.prowlapp.com/) notification |
| [pushalot](Plugins/Notifiers/pushalot.md) | Send a [Pushalot](https://pushalot.com/) notification |
| [pushbullet](Plugins/Notifiers/pushbullet.md) | Send a [Pushbullet](https://www.pushbullet.com/) notification |
| [pushover](Plugins/Notifiers/pushover.md) | Send a [Pushover](https://pushover.net/apps/clone/Flexget) notification |
| [pushsafer](Plugins/Notifiers/pushsafer.md) | Send a [Pushsafer](https://www.pushsafer.com/en/FlexGet) notification |
| [rapidpush](Plugins/Notifiers/rapidpush.md) | Send a [Rapidpush](https://rapidpush.net/) notification |
| [discord](Plugins/Notifiers/discord.md) | Send a [Discord](https://discordapp.com/) notification |
| [slack](Plugins/Notifiers/slack.md) | Send a [Slack](https://slack.com/) notification |
| [sms_ru](Plugins/Notifiers/sms_ru.md) | Send a [SMS.RU](http://sms.ru/) notification |
| [telegram](Plugins/Notifiers/telegram.md) | Send a [Telegram](https://telegram.org/) notification |
| [xmpp](Plugins/Notifiers/xmpp.md) | Send an [XMPP](https://xmpp.org/) notification |
| [ms_teams](Plugins/Notifiers/ms_teams.md) | Send a [Microsoft Teams](https://products.office.com/en-us/microsoft-teams/group-chat-software) notification |
| [bark](Plugins/Notifiers/bark.md) | Send a [Bark](https://github.com/Finb/Bark/blob/master/README.en.md) notification |

### FlexGet internal output

Use accepted entries as an input for various FlexGet plugins such as add to movie queue, set series begin & etc.

| **Keyword** | **Description** |
| --- | --- |
| [digest](Plugins/digest.md) | Collects entries from tasks to be combined into another task (usually for notification.) |
| [series_remove](Plugins/series_remove.md) | Remove accepted series \ episodes from the [series](Plugins/series.md) plugin |
| [set_series_begin](Plugins/set_series_begin.md) | Set the first episode to download for series. |
| [list_add](Plugins/List/list_add.md) | Use this plugin to add accepted entries to another list plugin. |
| [list_remove](Plugins/List/list_remove.md) | Use this plugin to remove accepted entries to another list plugin. |

### File operations output

Perform different file operations using accepted entries.

| **Keyword** | **Description** |
| --- | --- |
| [copy](Plugins/copy.md) | Copy local files. |
| [decompress](Plugins/decompress.md) | Extract Zip and RAR files. |
| [delete](Plugins/delete.md) | Delete local files. |
| [download](Plugins/download.md) | Download passed entries into given path. |
| [exec](Plugins/exec.md) | Executes commands on entries. |
| [ftp_download](Plugins/ftp_download.md) | Download entries retrieved from [ftp_list](Plugins/ftp_list.md) |
| [move](Plugins/move.md) | Move local files. |
| [sftp_download](Plugins/sftp_download.md) | Download files from an SFTP server |
| [sftp_upload](Plugins/sftp_upload.md) | Upload files to an SFTP server |
| [symlink](Plugins/symlink.md) | Symlink local files. |

### Generators output

Generate custom output using accepted entries.

| **Keyword** | **Description** |
| --- | --- |
| [make_html](Plugins/make_html.md) | Generate HTML file from passed entries. |
| [make_rss](Plugins/make_rss.md) | Generate RSS-feed file from passed entries. |

## Metadata

Retrieve additional data from internal parsers or 3rd party sites. Used for population of more fields than default or to actively perform data retrieval for specific input types.

These provide metainfo (ie. fields) to [Entry](/Entry).

| Keyword | Description |
| --- | --- |
| [imdb_lookup](Plugins/imdb_lookup.md) | Enable imdb parsing for imdb fields on-demand. |
| [rottentomatoes_lookup](Plugins/rottentomatoes_lookup.md) | Enable Rotten Tomatoes parsing for Rotten Tomatoes fields on-demand. |
| [thetvdb_lookup](Plugins/thetvdb_lookup.md) | Fetch series information from http://thetvdb.com/ |
| [tmdb_lookup](Plugins/tmdb_lookup.md) | Enable http://www.themoviedb.org/ parsing for tmdb fields on-demand. |
| [torrent_files](/Plugins/torrent_files) | Builtin. Parse torrent files for metadata |
| [trakt_lookup](Plugins/trakt_lookup.md) | Enable http://trakt.tv/ parsing for trakt fields on-demand. |
| [tvmaze_lookup](Plugins/tvmaze_lookup.md) | Enable http://tvmaze.com/ parsing for tvmaze fields on-demand. |
| [bluray_lookup](Plugins/bluray_lookup.md) | Enable http://m.blu-ray.com/ parsing for bluray fields on-demand. |
| [nfo_lookup](Plugins/nfo_lookup.md) | Read movie information from an [nfo file](http://kodi.wiki/view/NFO_files) (specially useful for [Kodi](https://kodi.tv/) libraries).
| [anime_relations](/Plugins/anime_relations) | Populate IDs for different anime databases, TVDB, TMDB and IMDB |
| [check_subtitles](Plugins/check_subtitles.md) | Check subtitles presence for local files. |
| [metainfo_movie](Plugins/metainfo_movie.md) | Call internal movie parser to parse task entries and generated movie related data. |
| [metainfo_series](Plugins/metainfo_series.md) | Use internal series parser to parse task entries and generated series related data. |

## Modification

Plugins that can manipulate data and perform various operations.

### Request operations

Perform various operations on request that are being sent and received. 

| **Keyword** | **Description** |
| --- | --- |
| [cfscraper](Plugins/cfscraper.md) | Enables cloudflare scraping in a task. |
| [convert_magnet](Plugins/convert_magnet.md) | Converts magnet uris to torrent files using libtorrent |
| [cookies](Plugins/cookies.md) | Use FireFox3 cookies. |
| [domain_delay](Plugins/domain_delay.md) | Sets a minimum interval between requests to specific domains. |
| [formlogin](Plugins/formlogin.md) | Log in to web site via login form. |
| [headers](Plugins/headers.md) | Modify HTTP headers. |
| [proxy](Plugins/proxy.md) | Use a proxy to access resources. |
| [urlrewrite_search](Plugins/urlrewrite_search.md) | Search for download URL from supported sites by using entry title. |

### 3rd Party Site Request Operations

| **Keyword** | **Description** |
| --- | --- |
| [wp_auth](Plugins/wp_auth.md) | Access WordPress [s2Member](https://s2member.com/) protected RSS feeds. |
| [rutracker](Plugins/rutracker.md) | Supports downloading torrents from rutracker. |

### File operations

Perform file oriented operations.

| **Keyword** | **Description** |
| --- | --- |
| [add_trackers](Plugins/add_trackers.md) | Add trackers to torrents. |
| [extension](Plugins/extension.md) | Force a file extension. |
| [free_space](Plugins/free_space.md) | Abort task when drive space is low. |
| [path_by_ext](Plugins/path_by_ext.md) | Change (download) path based on file-type (extension). |
| [path_by_space](Plugins/path_by_space.md) | Select a path based on disk stats |
| [remove_trackers](Plugins/remove_trackers.md) | Remove trackers from a torrent. |
| [set](Plugins/set.md) | Set 'path' or other info per task. Can be dynamic per entry. |

### Data operations

Manipulate relevant data based on input.

| **Keyword** | **Description** |
| --- | --- |
| [assume_quality](Plugins/assume_quality.md) | Make assumptions about the qualities of releases. |
| [manipulate](Plugins/manipulate.md) | Allows regexp manipulation for entries. |
| [parsing](Plugins/parsing.md) | Configure another parser for series and movie titles. (can help if IMDB/TMDB/TVDB lookup fails too often) |
| [pathscrub](Plugins/pathscrub.md) | Cleans invalid characters from generated path/file names. (Used by other plugins that generate files.) |
| [torrent_scrub](Plugins/torrent_scrub.md) | Removes non-standard keys like libtorrent resume information from downloads (which prevents the torrent from properly starting in Rtorrent). |
| [urlrewrite](Plugins/urlrewrite.md) | User regexp for URL Rewriting. |
| [rmz](Plugins/rmz.md)| URL rewrite plugin for rmz.cr rss feed. Filehoster links to be grabbed can be configured.
| [rlsbb](Plugins/rlsbb.md)| URL rewrite plugin for rlsbb.ru rss feed. Filehoster links to be grabbed and comment parsing can be configured.

### FlexGet internal operations

Perform various FlexGet operations.

| **Keyword** | **Description** |
| --- | --- |
| [archive](Plugins/archive.md) | Archive all seen entries for searchable database for later retrieval. |
| [delay](Plugins/delay.md) | Adds artificial delay into a task. |
| [disable](Plugins/disable.md) | Disable builtin plugin(s) from a task, or plugins included from a template. |
| [include](Plugins/include.md) | Include configuration from another yaml file. |
| [interval](Plugins/interval.md) | Maintain minimum poll interval for the task. |
| [log_filter](Plugins/log_filter.md) | Filter prevent certain messages from being logged. |
| [manual](Plugins/manual.md) | Only run the task when explicitly specified. |
| [max_reruns](Plugins/max_reruns.md) | Limit the maximum number of task reruns. |
| [no_entries_ok](Plugins/no_entries_ok.md) | Silence warnings about task not producing entries, for tasks where that is normal. |
| [priority](Plugins/priority.md) | Change task execution order. |
| [plugin_priority](Plugins/plugin_priority.md) | Change plugin priorities. |
| [remember_rejected](Plugins/remember_rejected.md) | Remember rejections and reject them in future runs. |
| [reorder_quality](Plugins/reorder_quality.md) | Reorder [qualities](Qualities.md) to make one quality better or worse than another. |
| [retry_failed](Plugins/retry_failed.md) | Save failed entries so they can be retried. [Builtin](/Builtin) |
| [run_task](Plugins/run_task.md) | Trigger exectution of another task.
| [variables](Plugins/variables.md) | Replace specific jinja2 values in config before executing tasks. |
| [sequence](Plugins/sequence.md) | Allows the same plugin to be configured multiple times in a task. |
| [sleep](Plugins/sleep.md) | Causes a pause to occur at a specified point during task execution. |
| [sort_by](Plugins/sort_by.md) | Sort entries in a task. |
| [template](Plugins/template.md) | Provides global configuration and named templates. |
| [verify_ssl_certificates](Plugins/verify_ssl_certificates.md) | Can turn off SSL certificate verification on a task. |
| [version_checker](Plugins/version_checker.md) | Checks if user is running latest Flexget version on a given interval. |

## Daemon

These plugins are specifically for when FlexGet is being used in daemon mode. They differ from the other plugins documented here, in that they should be configured at the root of your config. Not inside any tasks or templates.

| **Keyword** | **Description** |
| --- | --- |
| [scheduler](Plugins/Daemon/scheduler.md) | Executes tasks with a given interval or schedule while daemon is running. |
| [irc](Plugins/Daemon/irc.md) | Connect a bot to an IRC channel and act on tracker announcements.|

## Command Line Interface

Use `flexget --help` for full list of subcommands. `--help` can also be used with any of the subcommands for further help text.

| Command | Description |
| --- | --- |
| [inject](Plugins/cli/inject.md) | Inject entries into tasks from the CLI. |
| [service](Plugins/cli/service.md) | **`EXPERIMENTAL`** A Windows service installer for the FlexGet daemon. |

### `execute` command options

Use `flexget execute --help` for full option list.

| Argument | Description |
| --- | --- |
| [--cli-config](Plugins/--cli-config.md) | Allow using values from commandline in YML-configuration file. |
| [--dump](Plugins/--dump.md) | Display all entries after task execution. |
| [--tasks](Plugins/--tasks.md) | Executes only the specified task(s) |
| [--inject](Plugins/--inject.md) | Injects custom entry into task(s). |
| [--try-regexp](Plugins/try_regexp.md) | Test how regexps work on task(s) interactively. |

## Third-party plugins

Plugins can be installed by simply placing them in a `plugins` folder alongside your configuration file. (This would usually be `~/.flexget/plugins/`, however it may be different if your config is in a different [location](/Configuration#location).) It is also possible to package plugins in a separate Python package like [FlexGet extras](https://github.com/Flexget/extras).

There is a list of [third-party and extra plugins](Plugins/ThirdPartyExtras.md) available, which are plugins that are not common, actively maintained or are otherwise unsuitable for main distribution.
