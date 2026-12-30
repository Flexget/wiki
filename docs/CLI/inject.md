---
title: inject
description: Add an entry to tasks by hand.
---

# flexget inject

Runs tasks with an entry you give, instead of the ones from their inputs. Useful for downloading something your filters didn't accept, or for testing.

If you only give a URL, FlexGet asks the server for a file name to use as the title. The command fails if there isn't one.

## Examples

Download something with the outputs of the task `tv`:

```bash
flexget inject "Some.Show.S01E01.720p" "http://example.com/file.torrent" --accept --tasks tv
```

Test how a task would treat a title:

```bash
flexget --test inject "Some.Show.S01E01.720p" "http://example.com/file.torrent" --tasks tv
```

You can also use all the [arguments of `execute`](execute.md#arguments). Without `--tasks`, the entry goes to every task.

## Arguments

<!-- options: inject -->

| Argument | Description |
| --- | --- |
| `<title/url>` | Title or url of the entry to inject. |
| `[<url>]` | Url of the entry to inject. |
| `--force` | Prevent any plugins from rejecting this entry. |
| `--accept` | Accept this entry immediately upon injection. |
| `--fields NAME=VALUE [NAME=VALUE ...]` | Set fields of the entry. |

<!-- /options -->
