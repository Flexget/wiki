---
title: Command line
description: How to use the flexget command, and what each command does.
---

# Command line

You control FlexGet with the `flexget` command:

```text
flexget [options] COMMAND [arguments]
```

The order matters. [General options](#general-options) such as `--test` go before the command, and the command's own arguments after it:

```bash
flexget --test execute --tasks movies
```

Add `--help` to any command to see its arguments:

```bash
flexget series begin --help
```

With Docker, run commands inside the container: `docker compose exec flexget flexget status`.

## Commands

### Run tasks

| Command | Purpose |
| --- | --- |
| [`execute`](CLI/execute.md) | Run tasks now |
| [`daemon`](CLI/daemon.md) | Start, stop and control the [daemon](Daemon.md) |
| [`check`](CLI/check.md) | Look for mistakes in the configuration |
| [`status`](CLI/status.md) | See when tasks ran and how they did |
| [`inject`](CLI/inject.md) | Add an entry to tasks by hand |

### What FlexGet remembers

| Command | Purpose |
| --- | --- |
| [`seen`](CLI/seen.md) | Search and edit the list of things already downloaded |
| [`history`](CLI/history.md) | List what has been accepted |
| [`rejected`](CLI/rejected.md) | See and clear remembered rejections |
| [`failed`](CLI/failed.md) | See and clear remembered failures |
| [`backlog`](CLI/backlog.md) | See and clear entries kept for later |
| [`archive`](CLI/archive.md) | Search the archive and use old entries again |
| [`database`](CLI/database.md) | Maintain the database |

### Series and lists

| Command | Purpose |
| --- | --- |
| [`series`](CLI/series.md) | See and manage the series you follow |
| [`series-list`](CLI/series-list.md) | Manage series lists |
| [`movie-list`](CLI/movie-list.md) | Manage movie lists |
| [`entry-list`](CLI/entry-list.md) | Manage entry lists |
| [`regexp-list`](CLI/regexp-list.md) | Manage lists of regular expressions |
| [`pending`](CLI/pending.md) | Approve or reject entries that wait for you |
| [`pending-list`](CLI/pending-list.md) | Manage pending lists |

### Accounts and connections

| Command | Purpose |
| --- | --- |
| [`trakt`](CLI/trakt.md) | Connect to your Trakt account |
| [`irc`](CLI/irc.md) | Control IRC connections |
| [`web`](CLI/web.md) | Set the password and token of the web interface |
| [`torznab`](CLI/torznab.md) | See what a Torznab indexer supports |

### Information

| Command | Purpose |
| --- | --- |
| [`plugins`](CLI/plugins.md) | List the available plugins |
| [`doc`](CLI/doc.md) | Show the documentation built in to a plugin |
| [`templates`](CLI/templates.md) | List the templates for messages and files |
| [`jinja-filters`](CLI/Jinja-Filters.md) | List the filters you can use in templates |
| [`export-schema`](CLI/export-schema.md) | Save the configuration schema for your editor |
| [`debug-info`](CLI/debug-info.md) | Show details to include in a bug report |

## General options

<!-- options: flexget -->

| Argument | Description |
| --- | --- |
| `-V, --version` | Print FlexGet version and exit. |
| `--test` | Show what would happen, without changing anything. |
| `-c CONFIG` | Specify configuration file. Default: config.yml. |
| `-l, --logfile LOGFILE` | Specify a custom logfile name/location. Default: flexget.log in the config directory. |
| `-L, --loglevel LEVEL` | Set the verbosity of the logger. Levels: NONE, CRITICAL, ERROR, WARNING, INFO, VERBOSE, DEBUG, TRACE. |
| `--profile [OUTFILE]` | Use the python profiler for this run to debug performance issues. |
| `--cron` | Use when executing FlexGet non-interactively: allows background maintenance to run, disables stdout and stderr output, reduces logging level. |
| `--debug-db-sessions` | Debug session starts and ends, for finding problems with db locks. |
| `--debug-warnings` | Elevate warnings to errors for debugging purposes, so a traceback is shown. |
| `--mem-usage` | Display memory usage debug information. |


<!-- /options -->

With `--test`, FlexGet works on a copy of the database and plugins don't download or change anything. Plugins you have added yourself might not support this.

## Output styles

Commands that print a table have two options for changing how it looks:

| Argument | Description |
| --- | --- |
| `--table-type STYLE` | One of `plain`, `porcelain`, `single`, `double`, `github` or `heavy-head` |
| `--porcelain` | Simple output for scripts, the same as `--table-type porcelain` |

They go after the last command word:

```bash
flexget series list --porcelain
```

```text
Name     |Begin|Last Encountered|Age|Downloaded|Identified By
Some Show|-    |S01E02          |0h |720p hdtv |ep
```
