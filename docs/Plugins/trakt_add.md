---
title: trakt_add
---

# Trakt Add

!!! danger ""
    Plugin Replaced!

This plugin was replaced with [list_add](List/list_add.md) and [trakt_list](List/trakt_list.md) in v2.1.0.

The below information is stored for archival purposes and can no longer be used with FlexGet.

## Archived information

**IMPORTANT:**

*   Please see [trakt](trakt.md) on how to authorize Flexget to access your private Trakt.tv account.**

This plugin will add accepted movies/tv episodes to one of your [trakt.tv](http://trakt.tv) lists.

This plugin can be added to any of your tasks that deal with movies/series, or it can be used with the [filesystem](filesystem.md) plugin to add all your already acquired episodes/movies on trakt.tv to a specified list.

Please note that `account` is **required**.

**Configuration:**

```text
trakt_add:
  username: <trakt username>
  account: <flexget account name>
  list: <list name>
  type: [auto|shows|seasons|episodes|movies]
```

The `list` option can be one of the built in trakt lists, `collection`, `watched`, or `watchlist`, or the name of one of your custom trakt lists.

Setting the `type` option to anything but auto (the default) forces entries to be of a given item type or not be added.
