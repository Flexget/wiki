---
title: Daemon
description: How FlexGet works when it stays running in the background.
---

# Daemon

The daemon is FlexGet running continuously in the background. It executes your tasks on a schedule, and some features, such as the [web interface](Web-UI.md) and [IRC](Plugins/Daemon/irc.md), only work while it is running.

To have it start with your computer, see [Run automatically](Install/Autostart.md). The Docker image runs it for you.

## Start and stop

```bash
flexget daemon start
```

This keeps running in the terminal until you press Ctrl+C. Add `-d` to send it to the background, except on Windows. For regular use, let the operating system start it instead.

```bash
flexget daemon status
flexget daemon stop
```

`stop` lets the current task finish first. Add `--wait` to also finish the tasks waiting in the queue.

## Scheduling

Without any configuration, the daemon runs every task once an hour. Use the [scheduler](Plugins/Daemon/scheduler.md) to choose [when each task runs](Configuration.md#choose-when-tasks-run).

## Changing the configuration

The daemon notices when `config.yml` changes and starts using it before the next task runs. If the new version has a mistake, the daemon logs the error and continues with the old one, so run `flexget check` after editing.

To load it right away:

```bash
flexget daemon reload-config
```

If you start the daemon with `--no-autoreload-config`, this is the only way.

## Using other commands

You can use all [commands](CLI.md) while the daemon is running. They are passed to it, and you see the output as usual. For example, `flexget execute` puts the tasks in the daemon's queue, so they never run at the same time as scheduled ones.

This only works for commands that use the same `config.yml` as the daemon.

## Log

The daemon writes to `flexget.log`, next to your `config.yml`. For more detail, set the level when starting it:

```bash
flexget --loglevel debug daemon start
```

All the arguments are listed in [`flexget daemon`](CLI/daemon.md).
