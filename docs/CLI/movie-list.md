---
title: movie-list
description: Manage movie lists.
---

# flexget movie-list

Manages the lists of the [`movie_list`](../Plugins/List/movie_list.md) plugin. If you don't name a list, `movies` is used.

## Examples

Add a movie. The list is created if it doesn't exist:

```bash
flexget movie-list add movies "Big Buck Bunny" -i imdb_id=tt1254207
```

The movie is looked up from online databases, and isn't added if it can't be found. The identifiers are optional, but make sure the right movie is found. Adding a movie that is already on the list replaces its identifiers.

See what's on the list, and remove something:

```bash
flexget movie-list list movies
flexget movie-list del movies "Big Buck Bunny"
```

## Arguments

<!-- options: movie-list -->

### movie-list all

Shows all existing movie lists.


Supports [output styles](../CLI.md#output-styles).

### movie-list list

List movies from a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of movie list to operate on (Default is 'movies'). |

Supports [output styles](../CLI.md#output-styles).

### movie-list add

Add a movie to a list.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of movie list to operate on (Default is 'movies'). |
| `<movie title>` | Title of the movie. |
| `-i, --identifiers <identifiers> [<identifiers> ...]` | Can be a string or a list of string with the format imdb_id=XXX, tmdb_id=XXX, etc. |

### movie-list del

Remove a movie from a list using its title or ID.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of movie list to operate on (Default is 'movies'). |
| `<name or id>` | Title or ID of the movie. |

### movie-list purge

Removes an entire list with all of its movies. Use this with caution.

| Argument | Description |
| --- | --- |
| `[<list name>]` | Name of movie list to operate on (Default is 'movies'). |

<!-- /options -->
