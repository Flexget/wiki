---
title: identified_by
---

## Identified by

Specify how episode number is detected.

**Example:**

```
series:
  - pioneer one:
      identified_by: ep
```

Possible values: `ep`, `anime`, `sequence`, `date`, `id`, `auto`

Default value is `auto` which uses episode history to detect what to use. In absence of reliable history all formats are accepted, except `anime`, which always has to be set explicitly.

### What is "ep"

Series which are identified by season, episode. 

**Examples:**

*   S01E02
*   01x02

### What is "anime"

Same as `ep`, but also understands the numbering used in fansub releases. Use it for anime that is released in seasons, or whose releases mix both numbering styles.

```yaml
series:
  - some anime:
      identified_by: anime
```

| Title | Episode |
| --- | --- |
| `[Group] Some Anime - 05 [1080p]` | S01E05 |
| `[Group] Some Anime S2 - 05 [1080p]` | S02E05 |
| `[Group] Some Anime 2nd Season - 05 [1080p]` | S02E05 |
| `[Group] Some Anime - 05v2 [1080p]` | S01E05, as a [proper](propers.md) |
| `[Group] Some Anime - 1105 [1080p]` | S01E1105 |
| `Some Anime S02E05 1080p WEB` | S02E05 |

*   The season is 1 when the title does not have one.
*   Batches (`01-12`) and partial episodes (`12.5`) are not accepted.
*   OVAs, omake and other extras are not mistaken for regular episodes.
*   Episodes are stored as `ep`, so that is what `flexget series show` displays. Use the same format for [begin](begin.md), e.g. `S02E05`.
*   [next_series_episodes](../next_series_episodes.md) searches with `S02E05` and `2x05`, so it may not find releases that are only numbered like `S2 - 05`.

**Note:** When changing a series from `sequence` to `anime`, episodes that were already downloaded can be accepted again, because `5` and `S01E05` are different episodes in the history. Set [begin](begin.md) to the next episode you need to avoid this.

### What is "sequence"

Any series that are numbered in increasing order.

**Examples:**

*   01
*   23
*   157

### What is "date"

Series that are identified by air date.

**Examples:**

*   01-01-2012
*   2012.2.6
*   04-13-11

**Note:** If a date is ambiguous, due to different date formats used in different countries, the most recent interpretation is used (that isn't in the future.) You can use the `date_yearfirst` and `date_dayfirst` options to alter this behavior.

```
identified_by: date
date_yearfirst: yes
```

### What is "id"

Series that are identified by anything unique. There are not many built in regexps for this mode, it is mostly useful when your series do not fit into another mode, and you define your own `id_regexps`

**Examples:**

*   cat
*   foobar

Since id is free format, it doesn't support [tracking](tracking.md).

### Custom matching

FlexGet identifies almost everything by default, but sometimes it may be necessary to customize matching. This can be achieved via [ep_regexp and id_regexp](regexps.md).
