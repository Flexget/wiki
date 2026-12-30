---
title: daemon
description: Start, stop and control the background process.
---

# flexget daemon

Controls the [daemon](../Daemon.md), which stays running and executes tasks on a schedule. To start it with your computer, see [Run automatically](../Install/Autostart.md).

## Examples

Start in the current terminal, or in the background:

```bash
flexget daemon start
flexget daemon start -d
```

`-d` doesn't work on Windows.

Stop, after letting queued tasks finish:

```bash
flexget daemon stop --wait
```

## Arguments

<!-- options: daemon -->

### daemon start

Start the daemon.

| Argument | Description |
| --- | --- |
| `-d, --daemonize` | Causes process to daemonize after starting. |
| `--autoreload-config` | This option is already the default behavior. It is retained only for compatibility and will be removed in a future version. Please stop using this option. |
| `--no-autoreload-config` | Do not automatically reload the config from disk if the daemon detects any changes. |
| `--enable-tray-icon` | Enable the tray icon. |

### daemon stop

Shutdown the running daemon.

| Argument | Description |
| --- | --- |
| `--wait` | Wait for all queued tasks to finish before stopping daemon. |

### daemon status

Check if a daemon is running.


### daemon reload-config

Causes a running daemon to reload the config from disk.

<!-- /options -->
