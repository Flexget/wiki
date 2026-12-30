---
title: archive
description: Search the archive and use old entries again.
---

# flexget archive

Works with the database of the [`archive`](../Plugins/archive.md) plugin, which stores every entry its tasks have seen.

## Examples

Search for something:

```bash
flexget archive search "some show"
```

Run tasks with the entries whose numbers the search showed:

```bash
flexget archive inject 12 15
```

`inject` also accepts the [arguments of `execute`](execute.md#arguments).

## Arguments

<!-- options: archive -->

### archive search

Search from the archive.

| Argument | Description |
| --- | --- |
| `<keyword> [<keyword> ...]` | Keyword(s) to search for. |
| `--tags TAG [TAG ...]` | Tag(s) to search within. |
| `--sources SOURCE [SOURCE ...]` | Source(s) to search within. |

Supports [output styles](../CLI.md#output-styles).

### archive inject

Inject entries from the archive back into tasks.

| Argument | Description |
| --- | --- |
| `<id> [<id> ...]` | Archive ID of an item to inject. |
| `--immortal` | Injected entries will not be able to be rejected by any plugins. |

### archive tag-source

Tag all archived entries within a given source.

| Argument | Description |
| --- | --- |
| `<source>` | The source whose entries you would like to tag. |
| `<tag> [<tag> ...]` | The tag(s) you would like to apply to the entries. |

### archive consolidate

Migrate old archive data to new model, may take a long time.

<!-- /options -->
