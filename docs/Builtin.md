---
title: Built-in plugins
description: Plugins that are active in every task without configuration.
---

# Built-in plugins

Some plugins are active in every task, even if you don't mention them. These are the ones you may notice:

| Plugin | What it does |
| --- | --- |
| [`seen`](Plugins/seen.md) | Rejects what has been accepted before |
| [`seen_info_hash`](Plugins/seen_info_hash.md) | Rejects torrents that have been accepted before under another name |
| [`retry_failed`](Plugins/retry_failed.md) | Tries failed downloads again later, but not forever |

The rest work in the background, for example to recognize the quality from the title or to save the history. To list them all:

```bash
flexget plugins --builtins
```

## Change or turn off

To change how a built-in plugin works, add it to the task with the options you want:

```yaml
seen: local
```

To turn it off for one task, use [`disable`](Plugins/disable.md):

```yaml
disable:
  - seen
  - seen_info_hash
```

`disable: builtins` turns off all of them. This is rarely what you want, because it also stops [URL rewriters](URLRewriters.md) from working.
