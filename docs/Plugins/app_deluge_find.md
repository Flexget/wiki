---
title: app_deluge_find
---

# Find Deluge.app

!!! warning ""
    This plugin should no longer be needed as of FlexGet 2.16.0

!!! warning ""
    This plugin is developed and maintained by a third-party. FlexGet does not endorse its usage. Issues should be directed to the link below.

This plugin makes FlexGet work with [Deluge.app](http://dev.deluge-torrent.org/wiki/Download#AppleMacOSX) on macOS (instead of needing to have the `deluge` package and all of its dependencies installed in `site-packages`).

It does this by modifying the system `$PATH` when the plugin is initialized to reference the deluge package that is contained within `/Applications/Deluge.app`. The contrived name of the plugin is to ensure it runs _before_ the normal Deluge plugin, so that when that plugin tries to find the `deluge` package, it suceeds.

## Installation

Download the plugin from [GitHub](https://github.com/tubedogg/flexget-plugins/blob/master/app_deluge_find.py). Install it by placing the `app_deluge_find.py` file in `~/.flexget/plugins`.

## Usage

Add the plugin to any task which uses the [`deluge`](deluge.md) or [`from_deluge`](from_deluge.md) plugins. There are no options.

```yaml
app_deluge_find: yes
```

## Issues

Please direct any issues regarding this plugin to its author at [GitHub](https://github.com/tubedogg/flexget-plugins/issues).
