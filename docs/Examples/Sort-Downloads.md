---
title: Sort finished downloads
description: Rename finished downloads and move them into a media library.
---

# Sort finished downloads

Finds finished downloads, gives them tidy names and moves them to your library.

=== "Series"

    ```yaml title="config.yml"
    tasks:
      sort-tv:
        filesystem:
          path: /media/downloads/tv/
          recursive: yes
          regexp: '.*\.(avi|mkv|mp4)$'
        seen: local
        metainfo_series: yes
        require_field:
          - series_name
          - series_id
        regexp:
          reject:
            - \bsample\b
        accept_all: yes
        move:
          to: "/media/tv/{{ series_name }}/Season {{ series_season|pad(2) }}/"
          rename: "{{ series_name }} - {{ series_id }}"
          along:
            extensions:
              - srt
              - sub
    ```

    `My.Favorite.Show.S02E05.720p.WEB.mkv` becomes `My Favorite Show/Season 02/My Favorite Show - S02E05.mkv`.

=== "Movies"

    ```yaml title="config.yml"
    tasks:
      sort-movies:
        filesystem:
          path: /media/downloads/movies/
          recursive: yes
          regexp: '.*\.(avi|mkv|mp4)$'
        seen: local
        metainfo_movie: yes
        require_field:
          - movie_name
          - movie_year
        regexp:
          reject:
            - \bsample\b
        accept_all: yes
        move:
          to: "/media/movies/{{ movie_name }} ({{ movie_year }})/"
          rename: "{{ movie_name }} ({{ movie_year }})"
          along:
            extensions:
              - srt
              - sub
    ```

    `Big.Buck.Bunny.2008.1080p.BluRay.mkv` becomes `Big Buck Bunny (2008)/Big Buck Bunny (2008).mkv`.

!!! warning "Files with the same name are overwritten"

    Look at what would happen with `flexget --test execute` first. Only point the task at a directory for *finished* downloads, because it can't tell if a file is still being written.

- [`filesystem`](../Plugins/filesystem.md) creates an entry for each video file.
- [`metainfo_series`](../Plugins/metainfo_series.md) or [`metainfo_movie`](../Plugins/metainfo_movie.md) reads the details from the file name.
- [`require_field`](../Plugins/require_field.md) leaves files alone if their name wasn't understood.
- [`seen: local`](../Plugins/seen.md) allows files that another task downloaded.
- [`move`](../Plugins/move.md) moves the file, and `along` brings its subtitles.

## Keep seeding

A torrent client can't seed a file that has been moved away. Replace `move` with [`copy`](../Plugins/copy.md), which has the same options. Each file is copied only once.
