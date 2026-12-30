---
title: Download your movie watchlist
description: Search for the movies on your Trakt watchlist and download them.
---

# Download your movie watchlist

Searches for the movies on your [trakt.tv](https://trakt.tv) watchlist. To get a movie, add it to the watchlist from your phone or browser. FlexGet removes it from there once the movie is found.

First [connect FlexGet to your account](../CLI/trakt.md):

```bash
flexget trakt auth myaccount
```

```yaml title="config.yml"
tasks:
  movie-watchlist:
    discover:
      what:
        - trakt_list:
            account: myaccount
            list: watchlist
            type: movies
      from:
        - torznab:
            url: http://localhost:9117/api/v2.0/indexers/all/results/torznab/
            apikey: YOUR_API_KEY
            searcher: movie
      interval: 1 day
    quality: 1080p+ bluray|webdl
    trakt_lookup: yes
    list_match:
      from:
        - trakt_list:
            account: myaccount
            list: watchlist
            type: movies
    seen_movies: strict
    transmission:
      host: localhost
      port: 9091
      path: /media/movies/
```

- [`discover`](../Plugins/discover.md) searches for every movie on the list, each at most once a day. [Search for missing episodes](Search-Series.md) shows how to search Usenet instead.
- [`quality`](../Plugins/quality.md) rejects releases you don't want, such as cinema recordings.
- [`trakt_lookup`](../Plugins/trakt_lookup.md) works out which movie each search result is.
- [`list_match`](../Plugins/List/list_match.md) accepts one release of each movie on the list, and then removes the movie from the list. To keep it there, add `remove_on_match: no`.

## Keep the list in FlexGet

If you don't use Trakt, replace `trakt_list` with [`movie_list`](../Plugins/List/movie_list.md) in both places:

```yaml
- movie_list: watchlist
```

Then add movies [on the command line](../CLI/movie-list.md):

```bash
flexget movie-list add watchlist "Big Buck Bunny (2008)"
```
