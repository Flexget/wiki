---
title: irc
description: Control IRC connections.
---

# flexget irc

Shows and controls the connections of the [`irc`](../Plugins/Daemon/irc.md) plugin. The [daemon](../Daemon.md) must be running.

If you don't name a connection, the command applies to all of them.

```bash
flexget irc status
flexget irc restart
```

## Arguments

<!-- options: irc -->

### irc status

Shows status for specific irc connection.

| Argument | Description |
| --- | --- |
| `[<irc connection>]` | Title of the irc connection. |

Supports [output styles](../CLI.md#output-styles).

### irc restart

Restart an irc connection.

| Argument | Description |
| --- | --- |
| `[<irc connection>]` | Title of the irc connection. |

### irc stop

Stops an irc connection.

| Argument | Description |
| --- | --- |
| `[<irc connection>]` | Title of the irc connection. |

<!-- /options -->
