---
title: ThirdPartyExtras
---

# Third-Party and Extra Plugins

These are plugins that are made by third parties, not common, actively maintained or are otherwise unsuitable for main distribution.

### Adding Your Plugin

To add your plugin to this list, open a pull request in the [documentation repository](https://github.com/Flexget/wiki):

1. Create the page `docs/Plugins/my_plugin_name.md`. Use the name of your plugin in the configuration as the file name. You can use [`app_deluge_find`](app_deluge_find.md) as an example.
2. Explain what the plugin does, how to install it, and what its options are. Include an example configuration.
3. Link to the plugin's source code, and to the place where users can report problems with it.
4. Add a row to the table below.

### Third-Party Plugins

Each page has a download link and installation instructions.

| **Name** | **Description** |
| --- | --- |
| [`app_deluge_find`](app_deluge_find.md) | Plugin specifically for macOS which provides compatibility with Deluge.app (instead of requiring installation of the deluge package). |

### FlexGet Extras Package

These plugins are not included in the core package and must be installed from the FlexGet [GitHub repository](https://github.com/Flexget/extras).

| **Name** | **Description** |
| --- | --- |
| `uoccin_emit` | Produce entries from a [Uoccin](https://github.com/tarzasai/Uoccin) data file |
| `uoccin_collection_add` | Mark all the accepted movies/episodes as collected in the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_collection_remove` | Unmark all the accepted movies/episodes as collected in the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_watched_true` | Mark all the accepted movies/episodes as watched in the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_watched_false` | Unmark all the accepted movies/episodes as watched in the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_watchlist_add` | Add all the accepted movies/series in the watchlist inside the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_watchlist_remove` | Remove all the accepted movies/series from the watchlist inside the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_subtitles` | Update the list of subtitles downloaded for the accepted movies/series in the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_lookup` | Fetch all the supported information from the [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
| `uoccin_reader` | Synchronize a [Uoccin](https://github.com/tarzasai/Uoccin) data file. |
