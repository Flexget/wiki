---
title: FileList
description: Search FileList with FlexGet.
---

# FileList

Searches [FileList](https://filelist.io), a private torrent site. You need an account. It searches by IMDb ID if the entry has one, otherwise by title.

```yaml
from:
  - filelist_api:
      username: YOUR_USERNAME
      passkey: YOUR_PASSKEY
      category: [Filme HD, Filme 4K]
```

You find the passkey in your [profile](https://filelist.io/my.php).

## Options

<!-- plugin: filelist_api -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `username` | text | **required** | Your user name. |
| `passkey` | text | **required** | Your passkey, not your password. |
| `category` | `Anime`, `Audio`, `Desene`, `Diverse`, `Docs`, `FLAC`, `Filme 3D`, `Filme 4K`, `Filme 4K Blu-Ray`, `Filme Blu-Ray`, `Filme DVD`, `Filme DVD-RO`, `Filme HD`, `Filme HD-RO`, `Filme SD`, `Jocuri Console`, `Jocuri PC`, `Linux`, `Mobile`, `Programe`, `Seriale 4K`, `Seriale HD`, `Seriale SD`, `Sport`, `TV`, `Videoclip`, `XXX` |  | One or more categories to search. All of them if left out. |
| `internal` | `yes`, `no` | `no` | Only find internal releases. |
| `moderated` | `yes`, `no` | `no` | Only find moderated torrents. |
| `freeleech` | `yes`, `no` | `no` | Only find freeleech torrents. |
| `doubleup` | `yes`, `no` | `no` | Only find torrents with double upload. |

<!-- /plugin -->

FileList can't sort the results. Use [`sort_by`](../Plugins/sort_by.md) in the task instead:

```yaml
sort_by:
  - field: torrent_seeds
    reverse: yes
```

## Fields

The results have the usual fields of a torrent, and `torrent_internal`, `torrent_moderated`, `torrent_freeleech` and `torrent_genres`.
