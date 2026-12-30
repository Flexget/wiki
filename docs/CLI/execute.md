---
title: execute
description: Run tasks now.
---

# flexget execute

Runs your tasks once. This is how you run FlexGet by hand, or from cron.

If a [daemon](../Daemon.md) is running, it does the work and the output is shown here.

## Examples

Run all tasks:

```bash
flexget execute
```

Run some of them. Quotes keep the shell from expanding the `*`:

```bash
flexget execute --tasks "tv-*" movies
```

See what would happen, without downloading anything:

```bash
flexget --test execute --tasks movies
```

Show the fields of accepted [entries](../Entry.md):

```bash
flexget --test execute --tasks movies --dump eval accepted
```

Mark everything a new task accepts as already downloaded, so that only later items are fetched:

```bash
flexget execute --tasks movies --learn
```

## Arguments

<!-- options: execute -->

| Argument | Description |
| --- | --- |
| `--tasks TASK [TASK ...]` | Run only specified task(s), optionally using glob patterns ("tv-*"). matching is case-insensitive. |
| `--learn` | Matches are not downloaded but will be skipped in the future. |
| `--no-cache` | Disable caches. works only in plugins that have explicit support. |
| `--cli-config VARIABLE=VALUE [VARIABLE=VALUE ...]` | Configuration parameters through commandline. |
| `--try-regexp` | Try regular expressions interactively. |
| `--discover-now` | Immediately try to discover everything. |
| `--tail-reset FILE|TASK` | Reset tail position for a file. |
| `--now` | Run task(s) even if the interval plugin would normally prevent it. |
| `-T, --template NAME` | Execute tasks using given template. |
| `-v, --verbose` | Verbose undecided entries. |
| `-s, --silent` | Don't verbose any actions (accept, reject, fail). |
| `--dl-path PATH` | Override path for download plugin, applies to all executed tasks. |
| `--dump [{eval,trace,accepted,rejected,undecided,failed,title} ...]` | Display all entries in task with fields they contain, use `--dump eval` to evaluate all lazy fields. Specify an entry state/states to only dump matching entries. |
| `--dump-config` | Display the config of each feed after template merging/config generation occurs. |
| `--stop-waiting NAME` | Stop timeframe for a given series. |

<!-- /options -->
