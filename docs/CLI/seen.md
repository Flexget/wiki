---
title: seen
description: Search and edit the list of things already downloaded.
---

# flexget seen

FlexGet remembers the entries it has accepted, so that they aren't downloaded again. The [`seen`](../Plugins/seen.md) plugin does this. Use this command to look at that list and change it.

## Examples

Find something. The search must match the whole title or URL, so use `*` for the rest:

```bash
flexget seen search "*Some.Show*"
```

Forget it, so that it can be downloaded again:

```bash
flexget seen forget "Some.Show.S01E01.720p"
```

Without `--task`, `forget` needs the exact title or URL. With `--task`, it accepts `*`. This makes FlexGet forget everything from one task:

```bash
flexget seen forget --task movies "*"
```

Mark something you downloaded elsewhere as seen. An IMDb identifier works for tasks that use [`seen_movies`](../Plugins/seen_movies.md):

```bash
flexget seen add "http://example.com/file.torrent"
flexget seen add tt0119698
```

For series, use [`flexget series`](series.md) instead.

## Arguments

<!-- options: seen -->

### seen forget

Forget entry or entire task from seen plugin database.

| Argument | Description |
| --- | --- |
| `<value>` | Title or URL to forget. |
| `--task TASK` | Forget only in specified task(s), optionally using glob patterns ("tv-*"). matching is case-insensitive. |

### seen add

Add a title or url to the seen database.

| Argument | Description |
| --- | --- |
| `<value>` | The title or url to add. |
| `--task TASK` | Add in specified task, matching is case-insensitive. Will make entry local to that task. |

### seen search

Search text from the seen database.

| Argument | Description |
| --- | --- |
| `<search term>` | Title or URL to search for. |
| `--task TASK` | Search only in specified task(s), optionally using glob patterns ("tv-*"). matching is case-insensitive. |

Supports [output styles](../CLI.md#output-styles).

<!-- /options -->
