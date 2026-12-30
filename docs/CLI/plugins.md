---
title: plugins
description: List the available plugins.
---

# flexget plugins

Lists every plugin in your version of FlexGet, with the [task phases](../Configuration.md#how-it-works) it takes part in.

```bash
flexget plugins --phase input
```

The [Plugins](../Plugins.md) page describes what they do.

## Arguments

<!-- options: plugins -->

| Argument | Description |
| --- | --- |
| `--interface INTERFACE` | Show plugins belonging to this interface. |
| `--phase PHASE` | Show plugins that act on this phase. |
| `--builtins` | Show just builtin plugins. |

Supports [output styles](../CLI.md#output-styles).

<!-- /options -->
