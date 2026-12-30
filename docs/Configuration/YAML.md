---
title: YAML and common mistakes
description: The parts of YAML you need, and how to fix common configuration errors.
---

# YAML and common mistakes

## YAML in short

A **key** and its **value** are separated by a colon and a space:

```yaml
quality: 720p
```

A key can contain other keys. They go on the following lines, indented by two more spaces:

```yaml
dog:
  name: barky
  age: 2
```

A **list** has one item per line, each starting with a dash and a space:

```yaml
toys:
  - ball
  - bone
```

When a list item has options, its name ends with a colon. The options are indented by two spaces from the *name*, which is four from the dash:

```yaml
toys:
  - ball:
      color: blue
      size: 70mm
  - bone
```

Everything after a space and `#` is a comment, which FlexGet ignores.

### When to use quotes

Put quotes around text that:

- contains a colon followed by a space, as in `"CSI: Miami"`
- contains a space followed by `#`
- starts with a special character, such as `[`, `{`, `%`, `*`, `&`, `!` or `@`
- contains `{{ }}` or `{? ?}`

If you aren't sure, use quotes. Single quotes are safest for regular expressions and Windows paths, because a backslash has a special meaning inside double quotes.

## Error messages

Run `flexget check` and start from the first problem it reports. The real mistake is often on the line before the one mentioned.

The suggested "MOST LIKELY REASON" is a guess, so look at the line itself too.

### mapping values are not allowed here

There is a colon where YAML doesn't expect one. Either a name with a colon needs quotes:

```yaml
series:
  - "CSI: Miami":
      quality: 720p
```

Or the line before is missing the colon at its end. Here it should be `- some series:`

```yaml
series:
  - some series
      quality: 720p
```

### found character '\t' that cannot start any token

The line is indented with a tab. Replace it with spaces. Most editors can do this automatically for `.yml` files.

### found unhashable key

A value that starts with `{{` or `{?` is missing its quotes:

```yaml
set:
  path: "/home/me/{{ series_name }}"
```

### Got `...`, expected: ...

A value has the wrong type, or a line is indented wrong. The part in brackets is the path to the problem. For example, `[/tasks/tv/series/0/quality]` is the `quality` option of the first series in the task `tv`, since counting starts from 0.

This common mistake gives the error ``Got `720p`, expected: dict``, because `quality` isn't indented far enough to belong to the series:

```yaml
series:
  - some series:
    quality: 720p
```

It should be:

```yaml
series:
  - some series:
      quality: 720p
```

A name with an unquoted colon, such as `- CSI: Miami`, causes the same kind of error.

### The key `...` is not valid here

The name is misspelled, or it is at the wrong level. Compare it with the example on the [plugin's page](../Plugins.md). Only [a few keys](../Configuration.md#top-level-keys) can be used without indentation.

### Trying to set value for `...` but it is already defined

The same key is used twice in one place, and only the last one counts. To use several feeds in one task, use [`inputs`](../Plugins/inputs.md).

### No configuration file found

There is no `config.yml` in any of the [places FlexGet looks](../Configuration.md#location). On Windows, check that the file isn't really named `config.yml.txt`.

## It runs, but doesn't do what I want

### Nothing is accepted

Run the task with `--test` and `-v` to see every entry that was left undecided:

```bash
flexget --test execute --tasks tv -v
```

If the entries are there, the filters don't match them. If they aren't, look at the input.

### Something was accepted before, but isn't now

FlexGet remembers accepted entries, so they aren't downloaded twice. Use [`flexget seen`](/CLI/seen) to make it forget one.

### RSS feed is not valid XML

Open the feed address in a browser. You may be getting a login page or an error page instead of a feed. If it does look like a feed, the W3C [feed validator](https://validator.w3.org/feed/) can tell you what's wrong with it.

### It works by hand, but not on a schedule

See [Run automatically](../Install/Autostart.md). The usual reasons are that the scheduled job needs the full path to `flexget`, or runs as a different user who has no `config.yml`.

If you're still stuck, see [how to ask for help](../Help.md).
