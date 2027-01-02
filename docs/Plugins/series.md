---
title: series
---

# Series

Intelligent filter for TV-series.

## Features

*   Episode history aware, no duplicate downloads - refer to [seen](seen.md) plugin page for more information
*   Plenty of [quality](series/quality.md) options
*   [Timeframe](series/timeframe.md), when used with sort_by plugin, selects the entry best matching the criteria in given timeframe
*   [Proper & Repack](series/propers.md) aware
*   Specials aware (grabs episodes with the series title and the word 'special')
*   Tries to ignore season packs (if not configured explicitly to get them), you can use [content_size](content_size.md) for extra insurance against them.
*   Supports double episodes. i.e. S01E01-E02
*   [Series searching support](/Cookbook/Series/Search) (via [discover](discover.md) and [next_series_episodes](next_series_episodes.md) plugins)

**Simple configuration:**

```
series:
  - some series
  - another series
```

If `some series` and `another series` have understandable episode
numbering any given episode is downloaded only once. FlexGet should support all known episode numbering schemes without any configuration, including dates.

So if we get same episode twice:

*   Some.Series.S2E10.720p.x264-FlexGet
*   Some.Series.S2E10.HR.x264-FooBar

Only one of them is downloaded, with default configuration the first entry matching quality requirements is chosen. In this example we have no spesific requirements. To get the best quality within current execution you can sort qualities with [sort_by](sort_by.md) plugin.

```
sort_by:
  field: quality
  reverse: yes
```

However there are much better options avaialble in the plugin. For example specifying desired [quality](series/quality.md) or [timeframe](series/timeframe.md) to wait for one.

## Settings

The series plugin supports a number of settings to customize it's behavior. Though the examples show the settings being applied to a single series, they can all be applied to a group of series as well.

[How to configure settings per series](series/per_series_settings.md)  
[How to configure settings with groups](series/per_group_settings.md)

| **Option** | **Description** |
| --- | --- |
| [alternate_name](series/alternate_name.md) | Define other names which this show is also released as. |
| [assume_special](series/assume_special.md) | Assume any entry with no series numbering detected is a special and treat it accordingly. |
| [begin](series/begin.md) | Manually specify first episode to start series on. |
| [ep_regexp](series/regexps.md#episode-numbering-matching) | Manually specify regexp(s) that matches to episode, season numbering. |
| [exact](series/exact.md) | Configure exact matching behavior. Needed for series which have similar named series. Uses 'auto' mode as default. |
| [from_group](series/from_group.md) | Accept series only from given groups. |
| [id_regexp](series/regexps.md#episode-numbering-matching) | Manually specify regexp(s) that matches to series identifier (numbering). |
| [identified_by](series/identified_by.md) | Configure how episode numbering is detected. Uses 'auto' mode as default. |
| [name_regexp](series/regexps.md) | Manually specify regexp(s) that matches to series name. |
| [parse_only](series/parse_only.md) | Series plugin will not accept or reject any entries, merely fill in all metadata fields. |
| [path](series/path.md) | Set *path* field for this series. |
| [prefer_specials](series/prefer_specials.md) | Flag entries matching both special and a normal ID type as specials. |
| [propers](series/propers.md) | Configure how propers are handled. |
| [qualities](series/qualities.md) | Download all listed qualities when they become available. |
| [quality](series/quality.md) | Required quality. |
| [set](series/set.md) | Use [set](set.md) plugin to set any fields for this series. |
| [special_ids](series/special_ids.md) | Defines other IDs which will cause entries to be flagged as specials. |
| [specials](series/specials.md) | Turn off specials support for series. (on by default) |
| [target](series/timeframe.md) | The target quality that should be downloaded without waiting for `timeframe` to complete. |
| [timeframe](series/timeframe.md) | Wait given amount of time for specified quality to become available, after that fall back to best so far. |
| [upgrade](series/upgrade.md) | Keeps getting the better qualities as they become available. |
| [season_packs](series/season_packs.md) | Enable downloading season packs.

## Related plugins

These plugins are complementary to the series plugin.

| Name | Description |
| --- | --- |
| [all_series](all_series.md) | Grab all series in the task|
| [configure_series](configure_series.md) | Automatically configures series by using another input, some examples: [thetvdb_list](List/thetvdb_list.md), [trakt_list](List/trakt_list.md) and [filesystem](filesystem.md).<br> With this you don't need to maintain series configuration in the configuration file.  |
| [series_list](List/series_list.md) | Keep a list of series to follow, and edit it from the command line |
| [series_premiere](series_premiere.md) | Download all premieres|
| [next_series_episodes](next_series_episodes.md) | Emit next episodes for [discover](discover.md) |
| [next_series_seasons](next_series_seasons.md) | Emit next seasons for [discover](discover.md) |

## Notes

*   If the series appears in task(s) with slightly different naming conventions and spinoffs like FooBar and FooBar US read [this guide](series/closematch.md).
*   FlexGet respects *propers* which means that the same episode will be downloaded twice if the second one contains words such as `proper`, `repack`, `rerip`, or `real`.
*   If series name is written in multiple different ways, don't add them as separate series. This will confuse episode tracking.
*   Check [series cookbook](/Cookbook/Series) for more complete examples and advanced uses.
*   If using discover, existing collection can be imported with [this](/Cookbook/Series/SeedDB) recipe.

## Commandline interface

### `series` Commandline Arguments

The series plugin has several features available at the command line via the [`flexget series` command](/CLI/series).

### `execute` Commandline Arguments

There are also options to the `flexget execute` command which affect the series plugin:

Using `series begin` to set new starting point is recommended and should resolve any tracking issues. If you for some reason need to record episode into history it can be achieved with command `flexget inject "Pioneer One 05" --task <name> --learn`.

### \-\-stop-waiting &lt;name\>

Stops timeframe for given name, thus downloading any episode that is currently pending in the timeframe.
