---
title: --dump
description: Display all entries after task execution
published: true
date: 2026-12-30T11:25:17.000Z
tags: 
editor: markdown
dateCreated: 2026-12-30T11:25:17.000Z
---

# Command Line --dump option

Displays the entries of a task, with all their [fields](/Entry), after the task has run:

```bash
flexget --test execute --tasks movies --dump
```

Entries are grouped by state. Add one or more of these values to change what is shown:

| Value | Description |
| --- | --- |
| `accepted`, `rejected`, `undecided`, `failed` | Show only entries in the given states. |
| `title` | Show only the title of each entry. |
| `eval` | Look up the values of lazy fields, which are otherwise shown as `<LazyField>`. This can be slow. |
| `trace` | Also show which plugins processed the entry, and why it was accepted or rejected. |

For example, to find out why entries were rejected:

```bash
flexget --test execute --tasks movies --dump rejected title trace
```
