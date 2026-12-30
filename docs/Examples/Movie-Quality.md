---
title: Wait for better quality
description: Prefer one quality for movies, and settle for a lower one after a while.
---

# Wait for better quality

Downloads a movie in 1080p if it's available. If not, takes the 720p release after two days.

The `series` plugin can do this [by itself](Series.md#use-the-same-settings-for-many-series). Movies need two tasks:

```yaml title="config.yml"
templates:
  movies:
    rss: http://example.com/movies.xml
    imdb:
      min_score: 7.0
      min_votes: 10000
    seen_movies: strict
    transmission:
      host: localhost
      port: 9091
      path: /media/movies/

tasks:
  movies-1080p:
    template: movies
    priority: 1
    quality: 1080p

  movies-720p:
    template: movies
    priority: 2
    quality: 720p
    delay: 2 days
```

- [`template`](../Plugins/template.md) holds everything that the tasks have in common.
- [`delay`](../Plugins/delay.md) holds back what the second task finds, so it sees each release two days late.
- [`seen_movies`](../Plugins/seen_movies.md) works across tasks. If the first task got the movie in the meantime, the second one rejects it.
- [`priority`](../Plugins/priority.md) runs the 1080p task first.
