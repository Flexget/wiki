---
title: Write a plugin
description: Write a FlexGet plugin of your own, step by step.
---

# Write a plugin

A plugin is a Python file, and it doesn't have to be part of FlexGet. Save it in a directory called `plugins`, next to your `config.yml`, and FlexGet loads it at startup.

## A first plugin

This filter rejects entries whose title is too long:

```python title="plugins/title_length.py"
from flexget import plugin
from flexget.event import event


class TitleLength:
    """Reject entries with a long title."""

    schema = {'type': 'integer', 'minimum': 1}

    def on_task_filter(self, task, config):
        for entry in task.entries:
            if len(entry['title']) > config:
                entry.reject(f'title is longer than {config} characters')


@event('plugin.register')
def register_plugin():
    plugin.register(TitleLength, 'title_length', api_ver=2)
```

- **`schema`** describes what is allowed in the configuration, as a [JSON Schema](https://flexget.readthedocs.io/en/latest/contributor/Topic%20guides/Plugin%20schemas.html). This plugin takes a positive number. `flexget check` reports anything else as a mistake.
- **`on_task_filter`** is called when the task gets to its [filter phase](#phases). `config` is what the user wrote after the name of the plugin.
- **`plugin.register`** gives the plugin its name in the configuration. `api_ver` is always 2.

Try it with [`mock`](../Plugins/mock.md), which makes up entries for testing:

```yaml title="config.yml"
tasks:
  test:
    mock:
      - title: Short title
      - title: A title that is much too long for this task
    title_length: 20
    accept_all: yes
```

```bash
flexget --test execute --tasks test
```

The output shows that the second entry was rejected, and why:

```text
REJECTED: `A title that is much too long for this task` by title_length plugin because title is longer than 20 characters
ACCEPTED: `Short title` by accept_all plugin
```

If the daemon is running, restart it after you change a plugin.

## Phases

A task runs in phases. A plugin takes part in a phase by having a method with its name:

| Method | Used for |
| --- | --- |
| `on_task_prepare` | Changing the configuration of the task before it starts |
| `on_task_start` | Preparations |
| `on_task_input` | Creating entries. Return them as a list. |
| `on_task_metainfo` | Adding fields to entries |
| `on_task_filter` | Accepting and rejecting entries |
| `on_task_download` | Downloading files to a temporary location |
| `on_task_modify` | Changing accepted entries before output |
| `on_task_output` | Doing something with accepted entries |
| `on_task_learn` | Remembering what was done, for the next time |
| `on_task_exit` | Cleaning up |
| `on_task_abort` | Cleaning up when the task fails |

All of them take the arguments `task` and `config`.

If the order matters within a phase, put `@plugin.priority(...)` before the method. Plugins with a higher number run first, and the default is 128.

## Entries

[Entries](../Entry.md) work like Python dictionaries, so `entry['title']` is the title. Every entry needs a `title` and a `url`. To create one:

```python
from flexget.entry import Entry

entry = Entry(title='Some title', url='http://example.com/file')
```

Get entries from the task by their state: `task.accepted`, `task.rejected` and `task.failed`. `task.entries` has everything that isn't rejected or failed, which is what a filter usually needs. Change the state with `entry.accept()`, `entry.reject()` and `entry.fail()`, and give the reason as the argument.

## Problems and messages

Use the logger to tell the user what is going on:

```python
from loguru import logger

logger = logger.bind(name='title_length')
```

If the task can't go on, for example because a site is down, raise `plugin.PluginError('explanation')`. This aborts the task and shows the explanation without a traceback. For lesser problems, raise `plugin.PluginWarning`, which only logs it.

To fetch something from the internet, use `task.requests`. It works like the [Requests](https://requests.readthedocs.io) library, and follows settings such as [`headers`](../Plugins/headers.md) and [`proxy`](../Plugins/proxy.md).

## Support a site

Feeds often link to a page about the download instead of the file itself. A URL rewriter turns such links into download links:

```python title="plugins/example_site.py"
from flexget import plugin
from flexget.event import event


class UrlRewriteExample:
    """Turn detail pages of example.com into download links."""

    def url_rewritable(self, task, entry):
        return entry['url'].startswith('http://example.com/details/')

    def url_rewrite(self, task, entry):
        entry['url'] = entry['url'].replace('/details/', '/download/')


@event('plugin.register')
def register_plugin():
    plugin.register(UrlRewriteExample, 'example_site', interfaces=['urlrewriter'], api_ver=2)
```

It works in every task without any configuration. If a site only needs a simple replacement like this one, you can do it [in the configuration](../Plugins/urlrewrite.md) instead.

For [`discover`](../Plugins/discover.md) to search a site, add `'search'` to `interfaces` and a method `search(self, task, entry, config)` that returns a list of entries.

## Learn from the others

The best examples are [the plugins in FlexGet](https://github.com/Flexget/Flexget/tree/develop/flexget/plugins). Pick a small one that does something similar. Those for sites are in [`components/sites/sites`](https://github.com/Flexget/Flexget/tree/develop/flexget/components/sites/sites).

The contributor guide has more about [schemas](https://flexget.readthedocs.io/en/latest/contributor/Topic%20guides/Plugin%20schemas.html), [saving data in the database](https://flexget.readthedocs.io/en/latest/contributor/Topic%20guides/Database.html) and [managed lists](https://flexget.readthedocs.io/en/latest/contributor/Topic%20guides/List%20interface.html).

If your plugin would be useful to others, [send a pull request](../Developers.md#send-a-pull-request) to include it in FlexGet.
