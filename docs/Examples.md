---
title: Examples
description: Complete FlexGet configurations for common jobs, ready to copy and adapt.
---

# Examples

Each example is a complete `config.yml` for one job. Pick the closest one, change it to fit, and save it as your [configuration file](Configuration.md#location).

## Series

- **[Download series from a feed](Examples/Series.md)**: the usual starting point
- **[Search for missing episodes](Examples/Search-Series.md)**: find older episodes that are no longer in a feed
- **[Follow series from Trakt](Examples/Trakt-Series.md)**: manage your series on trakt.tv instead of in the configuration
- **[Discover new series](Examples/New-Series.md)**: download the first episode of new series, by genre
- **[Skip episodes you already have](Examples/Existing-Episodes.md)**: tell FlexGet about your existing library

## Movies

- **[Download well-rated movies](Examples/Movies.md)**: choose by rating, votes, genre and quality
- **[Download your movie watchlist](Examples/Movie-Watchlist.md)**: add a movie to your Trakt watchlist and FlexGet finds it
- **[Wait for better quality](Examples/Movie-Quality.md)**: prefer 1080p, but settle for 720p after a while

## Everything else

- **[Download anything by name](Examples/Anything.md)**: magazines, podcasts or Linux images
- **[Sort finished downloads](Examples/Sort-Downloads.md)**: rename and move files into your library
- **[Remove finished torrents](Examples/Remove-Torrents.md)**: clean up Transmission after seeding
- **[Send a daily email](Examples/Daily-Email.md)**: one summary of everything that was downloaded
- **[Publish an RSS feed](Examples/Make-RSS.md)**: pass what FlexGet picked on to another program

## Adapt an example

Replace these with your own:

- **Addresses** such as `http://example.com/tv.xml`, with the feed of a site you use.
- **Paths** such as `/media/tv/`. On Windows, write them in single quotes: `'D:\TV\'`.
- **Passwords and API keys**, preferably with [variables](Configuration.md#keep-passwords-in-a-separate-file) so they aren't in the file you share.

Then check the file, and see what it would do without downloading anything:

```bash
flexget check
flexget --test execute
```

## Use another download client

Most examples add torrents to Transmission. To use something else, replace the `transmission` part with one of these:

=== "Deluge"

    ```yaml
    deluge:
      host: localhost
      port: 58846
      username: me
      password: secret
      path: /media/downloads/
    ```

=== "qBittorrent"

    ```yaml
    qbittorrent:
      host: localhost
      port: 8080
      username: me
      password: secret
      path: /media/downloads/
    ```

=== "SABnzbd"

    ```yaml
    sabnzbd:
      url: http://localhost:8080/api?
      key: YOUR_API_KEY
      category: tv
    ```

=== "Watch directory"

    Saves the `.torrent` or `.nzb` file where your client looks for new ones. This doesn't work with magnet links.

    ```yaml
    download: /home/me/watch/
    ```

There are [more clients](Plugins.md) to choose from.

## Combine examples

A configuration has only one `tasks:` line. To use several examples, put all their tasks below it:

```yaml
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
    download: /home/me/watch/

  magazines:
    rss: http://example.com/books.xml
    regexp:
      accept:
        - Good Magazine
    download: /home/me/watch/
```

The same goes for `templates:` and `schedules:`. Once you have schedules, FlexGet [only runs the tasks they name](Configuration.md#choose-when-tasks-run).
