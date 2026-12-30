---
title: myepisodes_list
---

# MyEpisodes list

This plugin creates an [Entry](/Entry) for each show in your [myepisodes.com](http://www.myepisodes.com) show list.

This plugin is useful for example when used to control the series plugin using [configure_series](configure_series.md).  

## Plugin Settings

Currently the following settings are supported:

|  Option  |  Description  |
| --- | --- |
| **username** | This is your username at [myepisodes.com](http://www.myepisodes.com)  |
| **password** | Your [myepisodes.com](http://www.myepisodes.com) password.  |
| **strip_dates** | If set to `yes`, the year will be removed from the end of titles that contain them. |
| **include_ignored** | If set to `yes`, shows you've put on ignore will be included as well. |

## Config format

```
myepisodes_list:
  username: <value>
  password: <value>
  strip_dates: <yes|no>
  include_ignored: <yes|no>
```

### Example: Autoconfigure series

This example shows how the trakt_list plugin could be used with the [configure_series](configure_series.md) plugin in order to download all of the series you have included in a custom trakt list called 'following shows'.

```
configure_series:
  from:
    myepisodes_list:
      username: myepisodesusername
      password: myepodoespassword
  settings:
    quality: 720p
```

## Related plugins

*   You can use the [myepisodes](myepisodes.md) plugin for marking accepted entries as 'Acquired'.
