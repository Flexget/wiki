---
title: Download well-rated movies
description: Download movies from a feed by IMDb rating, votes, genre and quality.
---

# Download well-rated movies

Downloads the movies in a feed that have good ratings on IMDb.

```yaml title="config.yml"
tasks:
  movies:
    rss: http://example.com/movies.xml
    quality: 1080p+ bluray|webdl
    imdb:
      min_score: 7.0
      min_votes: 10000
      min_year: 2015
      reject_genres:
        - horror
        - musical
    seen_movies: strict
    transmission:
      host: localhost
      port: 9091
      path: /media/movies/
```

- [`quality`](../Plugins/quality.md) rejects everything except Blu-ray and web releases in at least 1080p. See the [possible qualities](../Qualities.md).
- [`imdb`](../Plugins/imdb.md) looks up each movie, and accepts it if it meets all the conditions.
- [`seen_movies`](../Plugins/seen_movies.md) makes sure you get each movie only once, even if it is released again under another name. `strict` also rejects anything that wasn't recognized as a movie.

To skip movies you already have on disk, add [`exists_movie`](../Plugins/exists_movie.md):

```yaml
exists_movie: /media/movies/
```
