---
title: Configuration
description: How a FlexGet configuration works, built up step by step.
---

# Configuration

Everything FlexGet does is described in one file, `config.yml`. This page builds one step by step and then covers the features you need as it grows.

If you haven't installed FlexGet yet, [start there](Install.md).

## How it works

A configuration contains **tasks**. Each task is a list of [plugins](Plugins.md), which do their work in this order:

1. **Input** plugins fetch items from somewhere, such as an RSS feed. Each item is called an [entry](Entry.md).
2. **Filter** plugins accept the entries you want and reject the ones you don't.
3. **Output** plugins do something with the accepted entries, such as download them.

The order you write the plugins in doesn't matter. Input always runs before filters, and filters before output.

## Build a task

The file is written in YAML, where indentation shows what belongs to what. Each level is **two more spaces**, never tabs.

### Input

This task is called `tv` and reads an RSS feed:

```yaml
tasks:
  tv:
    rss: http://example.com/feed.xml
```

`tv` is indented under `tasks`, because it is one of the tasks. [`rss`](Plugins/rss.md) is indented under `tv`, because it belongs to that task. You choose the task name yourself.

### Filter

FlexGet does nothing with an entry until a filter accepts it. The [`series`](Plugins/series.md) plugin accepts new episodes of the series you list:

```yaml
tasks:
  tv:
    rss: http://example.com/feed.xml
    series:
      - My Favorite Show
      - Another Good Show:
          quality: 720p
```

`series` lines up with `rss`, because both are plugins of the same task. Each series is a list item that starts with a dash.

The second series has an option of its own, so its name ends with a colon. The option goes on the next line, two spaces in from the *name* rather than from the dash. Here it only allows releases with the [quality](Qualities.md) 720p.

### Output

Finally, say what to do with accepted entries. The [`download`](Plugins/download.md) plugin saves the file to a directory:

```yaml
tasks:
  tv:
    rss: http://example.com/feed.xml
    series:
      - My Favorite Show
      - Another Good Show:
          quality: 720p
    download: /home/me/watch/
```

Many torrent and Usenet clients can watch a directory and start whatever appears there. FlexGet can also add downloads directly to clients such as [`transmission`](Plugins/transmission.md), [`deluge`](Plugins/deluge.md) and [`qbittorrent`](Plugins/qbittorrent.md).

This is a complete configuration. To add something to it, find a [plugin](Plugins.md) that does it and follow the examples on its page. If an example starts from the plugin name, indent all of it to fit inside your task.

## Check and test

Look for mistakes after every change:

```bash
flexget check
```

Warnings are usually safe to ignore, but errors must be fixed before FlexGet runs. [YAML and common mistakes](Configuration/YAML.md) explains the messages.

See what your tasks would do, without downloading anything:

```bash
flexget --test execute
```

The output shows which plugin accepted or rejected each entry, and why. To test a single task, add its name:

```bash
flexget --test execute --tasks tv
```

FlexGet remembers what it has accepted and won't download the same thing twice. Test runs don't affect this.

## Use several tasks

Add more tasks under `tasks`. Each has its own inputs, filters and outputs:

```yaml
tasks:
  tv-shows:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
    download: /home/me/watch/tv/

  tv-premieres:
    rss: http://example.com/tv.xml
    series_premiere: yes
    download: /home/me/watch/tv/

  movies:
    rss: http://example.com/movies.xml
    regexp:
      accept:
        - Big Buck Bunny
    download: /home/me/watch/movies/
```

Things to know:

- **Names:** similar names let you run a group of tasks with a wildcard, such as `flexget execute --tasks "tv-*"`.
- **Order:** tasks run in no particular order. Use [`priority`](Plugins/priority.md) if one has to run before another.
- **Same plugin twice:** a plugin can only appear once in a task. Use [`inputs`](Plugins/inputs.md) to combine several feeds, or [`sequence`](Plugins/sequence.md) to run any plugin many times.
- **Turning a task off:** start its name with an underscore, as in `_movies`.

## Share settings with templates

When tasks repeat the same settings, move them to a [template](Plugins/template.md):

```yaml
templates:
  tv:
    series:
      - My Favorite Show
      - Another Good Show
    download: /home/me/watch/tv/

tasks:
  first site:
    rss: http://example.com/feed.xml
    template: tv

  second site:
    rss: http://example.org/feed.xml
    template: tv
```

Both tasks now look for the same series.

## Keep passwords in a separate file

With [variables](Plugins/variables.md) you can keep secrets out of `config.yml`, which makes it safe to share when you ask for help. Put them in a second file in the same directory:

```yaml title="variables.yml"
transmission:
  username: me
  password: secret
```

Then name that file in `config.yml`, and use the values between `{?` and `?}`:

```yaml title="config.yml"
variables: variables.yml

tasks:
  tv:
    rss: http://example.com/feed.xml
    series:
      - My Favorite Show
    transmission:
      host: localhost
      port: 9091
      username: "{? transmission.username ?}"
      password: "{? transmission.password ?}"
```

## Choose when tasks run

When FlexGet [runs in the background](Install/Autostart.md), it executes every task once an hour. Use `schedules` to change that:

```yaml
schedules:
  - tasks: "tv-*"
    interval:
      minutes: 30
  - tasks: movies
    schedule:
      hour: 4
      minute: 30
```

This runs the TV tasks every 30 minutes, and `movies` every day at 4:30.

Once you add schedules, only the tasks they name are run. The [scheduler](Plugins/Daemon/scheduler.md) page has all the options.

This only applies to the daemon. If you use cron or Windows Task Scheduler, set the times there.

## Location

FlexGet uses the first `config.yml` it finds in these places:

1. The directory you run the command in
2. `~/.flexget/`, which is `C:\Users\YOURUSER\.flexget\` on Windows
3. `C:\Users\YOURUSER\flexget\` on Windows, or `~/.config/flexget/` on other systems

To use another file, give its path with `-c`:

```bash
flexget -c /path/to/other.yml check
```

The database and `flexget.log` are created in the same directory as the configuration file.

## Top-level keys

These are the only keys that aren't indented:

| Key | Purpose |
| --- | --- |
| `tasks` | What FlexGet does. Required. |
| `templates` | [Settings shared by tasks](Plugins/template.md) |
| `variables` | [Values defined elsewhere](Plugins/variables.md) |
| `schedules` | [When tasks run](Plugins/Daemon/scheduler.md) in the daemon |
| `web_server` | [Web interface and API](Web-UI.md) |
| `irc` | [Input from IRC channels](Plugins/Daemon/irc.md) |
| `log_filter` | Messages to leave out of the log |

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `FLEXGET_LOG_MAXBYTES` | `1024000` | Size at which a new `flexget.log` is started |
| `FLEXGET_LOG_MAXCOUNT` | `9` | How many old log files to keep |
| `FLEXGET_PLUGIN_PATH` | | Additional directories to load your own plugins from |

The [`series` command](/CLI/series#environment-variables) has its own.

## Next steps

- Find [plugins](Plugins.md) for the sites and programs you use.
- Start from a complete [example](Examples.md).
- Use [templating](Jinja.md) to build file names and paths from entry details.
