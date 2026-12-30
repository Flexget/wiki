---
title: Gazelle sites
description: Search Redacted and other Gazelle sites with FlexGet.
---

# Gazelle sites

Gazelle is the software behind many private torrent sites, mostly for music. There are three plugins for them:

- `redacted` for Redacted
- `gazellemusic` for other music sites
- `gazelle` for all others, with a plain search only

You need an account on the site. Accounts with two-factor authentication don't work.

They can be used to search with [`discover`](../Plugins/discover.md), or directly in a task to get the results of one search:

```yaml
tasks:
  music:
    gazellemusic:
      base_url: https://gazelle.example.com
      username: YOUR_USERNAME
      password: YOUR_PASSWORD
      artist: Some Artist
      format: FLAC
      release_type: album
    accept_all: yes
    download: ~/downloads
```

## Redacted

!!! danger "Always set `base_url`"
    Redacted has left the address `redacted.ch`, which now belongs to someone else. FlexGet still uses it unless you set `base_url`, and would send your user name and password there.

```yaml
from:
  - redacted:
      base_url: https://redacted.sh
      username: YOUR_USERNAME
      password: YOUR_PASSWORD
      format: FLAC
```

FlexGet warns that it is "using plugin designed for" the old address. That is fine.

`redacted` has the same options as `gazellemusic`, with these differences:

- `encoding` can't be `q8.x (VBR)`, and `format` can't be `Ogg Vorbis`.
- `media` can also be `Blu-ray`.
- `release_type` can also be `demo`, `concert recording` or `dj mix`.

## Options

These work in all three plugins:

<!-- plugin: gazelle -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `base_url` | text | **required** | Address of the site. |
| `username` | text | **required** | Your user name. |
| `password` | text | **required** | Your password. |
| `max_pages` | number |  | How many pages of results to read. 5 if left out. |
| `search` | text |  | Words to search for. |

<!-- /plugin -->

These work in `gazellemusic` and `redacted`:

<!-- plugin: gazellemusic -gazelle -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `artist` | text |  | Name of the artist. |
| `album` | text |  | Name of the album. |
| `year` | text or number |  | Year of the release. |
| `tags` | text |  | One or more tags. |
| `tag_type` | `any`, `all` |  | Whether a release needs `any` or `all` of the tags. |
| `encoding` | `192`, `APS (VBR)`, `V2 (VBR)`, `V1 (VBR)`, `256`, `APX (VBR)`, `V0 (VBR)`, `q8.x (VBR)`, `320`, `Lossless`, `24bit Lossless`, `Other` |  | The encoding of the music. |
| `format` | `MP3`, `FLAC`, `Ogg Vorbis`, `AAC`, `AC3`, `DTS` |  | The file format. |
| `media` | `CD`, `DVD`, `Vinyl`, `Soundboard`, `SACD`, `DAT`, `Cassette`, `WEB` |  | What the music was copied from. |
| `release_type` | `album`, `soundtrack`, `EP`, `anthology`, `compilation`, `single`, `live album`, `remix`, `bootleg`, `interview`, `mixtape`, `unknown` |  | The type of release. |
| `log` | `False`, `True`, `100%`, `<100%`, `yes`, `no` |  | Whether there is a log of the copying, or its score. |
| `leech_type` | `freeleech`, `neutral`, `either`, `normal` |  | Only find torrents with this download status. |
| `hascue` | `yes`, `no` |  | Whether there is a cue sheet. |
| `scene` | `yes`, `no` |  | Whether it is a scene release. |
| `vanityhouse` | `yes`, `no` |  | Whether it is a release by the artist. |

<!-- /plugin -->
