---
title: try_regexp
description: 
published: true
date: 2022-09-18T05:15:35.734Z
tags: 
editor: markdown
dateCreated: 2022-09-18T05:15:33.221Z
---

# Try regexp

Test regular expressions interactively against the entries of a task:

```bash
flexget --test execute --tasks movies --try-regexp
```

Type a regexp at the prompt to list the entries that match it, and the field where each match was found:

```
--> 1080p.*x265
```

All text fields are searched, not just the title. Matching is case-insensitive, and the regexp can match anywhere in the field.

| Command | Description |
| --- | --- |
| `exit` or Ctrl+D | Leave the prompt and continue with the task. If you run several tasks, the next one prompts again. |
| `continue` | Leave the prompt and run the remaining tasks without prompting. |

The task continues normally after the prompt, so use `--test` to avoid downloading anything.

Once the regexp works, use it in the [regexp](/Plugins/regexp) plugin. To see all fields of the entries, use [--dump](/Plugins/--dump).
