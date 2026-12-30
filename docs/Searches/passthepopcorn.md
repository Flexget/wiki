---
title: PassThePopcorn
description: Search PassThePopcorn with FlexGet.
---

# PassThePopcorn

Searches [PassThePopcorn](https://passthepopcorn.me/), a private torrent site for movies. You need an account. It searches by IMDb ID if the entry has one, otherwise by title.

```yaml
from:
  - passthepopcorn:
      apiuser: YOUR_API_USER
      apikey: YOUR_API_KEY
      passkey: YOUR_PASSKEY
```

- `apiuser` and `apikey` are in your profile, under Edit > Security. If they are empty, generate them and save the profile.
- `passkey` is on your profile page, and in every download link. Keep it secret.

!!! warning
    FlexGet waits 5 seconds between requests to the site. If you use [`domain_delay`](../Plugins/domain_delay.md), don't make it shorter, or the site may ban you. Check the site's own rules for scripts too.

## Options

<!-- plugin: passthepopcorn -->

| Option | Values | Default | Description |
| --- | --- | --- | --- |
| `apiuser` | text | **required** | Your API user. |
| `apikey` | text | **required** | Your API key. |
| `passkey` | text | **required** | Your passkey. |
| `tags` | `action`, `adventure`, `animation`, `arthouse`, `asian`, `biography`, `camp`, `comedy`, `crime`, `cult`, `documentary`, `drama`, `experimental`, `exploitation`, `family`, `fantasy`, `film.noir`, `history`, `horror`, `martial.arts`, `musical`, `mystery`, `performance`, `philosophy`, `politics`, `romance`, `sci.fi`, `short`, `silent`, `sport`, `thriller`, `video.art`, `war`, `western` |  | Only find movies with these tags. |
| `order_by` | `Relevance`, `Time added`, `Time w/o reseed`, `First time added`, `Year`, `Title`, `Size`, `Snatched`, `Seeders`, `Leechers`, `Runtime`, `IMDb rating`, `IMDb vote count`, `PTP rating`, `PTP vote count`, `MC rating`, `RT rating`, `Bookmark count` | `Time added` | What to sort the results by. |
| `order_desc` | `yes`, `no` | `yes` | Sort in descending order. |
| `freeleech` | `yes`, `no` |  | `yes` for freeleech torrents only, `no` for none of them. Both if left out. |
| `release_type` | `non-scene`, `scene`, `golden popcorn` |  | Only find this type of release. |
| `grouping` | `yes`, `no` | `no` | Sort groups of releases instead of single torrents. |

<!-- /plugin -->

## Fields

Besides the usual fields of a torrent, the results have `golden_popcorn`, `scene`, `checked`, `uploaded_at`, `torrent_tags`, `ptp_quality`, `ptp_resolution`, `ptp_source`, `ptp_container` and `ptp_codec`.
