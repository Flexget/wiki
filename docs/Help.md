---
title: Help
description: Find out what is wrong, ask for help and report bugs.
---

# Help

If something doesn't work, you can often find the reason yourself in a few minutes. If not, the community is happy to help.

## Find the problem

**Check the configuration.** This finds most mistakes, and says where they are:

```bash
flexget check
```

[YAML and common mistakes](Configuration/YAML.md) explains the messages.

**See what the task does.** A test run shows why each entry was accepted or rejected, without downloading anything:

```bash
flexget --test execute --tasks movies
```

**Look at the entries.** `--dump` shows every [field](Entry.md) of each entry, which helps when a filter doesn't do what you expect:

```bash
flexget --test execute --tasks movies --dump
```

**Read the log.** `flexget.log` is in the same directory as your configuration. To get a lot more detail, raise the log level:

```bash
flexget --loglevel debug execute --tasks movies
```

### Common problems

| Problem | Likely reason |
| --- | --- |
| Something isn't downloaded again | FlexGet [remembers what it has accepted](CLI/seen.md). Use `flexget seen forget`. |
| Nothing is accepted | Without a [filter](Configuration.md#filter) that accepts entries, nothing happens. |
| A task never runs | Once you have `schedules`, [only the tasks they name](Configuration.md#choose-when-tasks-run) are run. |
| It stopped working after an update | Your configuration may need a change. Check the [upgrade actions](UpgradeActions.md). |
| The task finds nothing new when you repeat it | An [`interval`](Plugins/interval.md) may prevent it. `flexget execute --now` ignores intervals. |

## Ask for help

- **[Forum](https://github.com/Flexget/Flexget/discussions):** best for longer questions. Search it first, as somebody may have had the same problem.
- **[Chat](#chat):** best for quick questions. It can take a while until someone is around, so stay online for the answer.

Tell what you want to do, what happens instead, and include:

- The part of the configuration that has the problem
- What FlexGet prints when you run the task
- The output of `flexget debug-info`

!!! warning "Remove your secrets first"

    Configurations and logs contain passwords and API keys. The addresses of private feeds often do too. [Variables](Configuration.md#keep-passwords-in-a-separate-file) keep them out of the file you share.

### Chat

All of these are connected, so you see the same discussion in each. Use the one you like:

- [Discord](https://discord.gg/W6CQrJx)
- [Matrix](https://matrix.to/#/#flexget:matrix.org) or [Gitter](https://app.gitter.im/#/room/#Flexget_Flexget:gitter.im)
- [Slack](https://join.slack.com/t/flexget/shared_invite/enQtNTQzNjM4MTY3ODYzLTA3NTRhZGNlMjBiN2FmNjZiZDVmZGQzMGFiODdhMWI1NjYyMzYwYWEyYjRlMGNjMWIzZTczMzMwZjdiODQ5OGI)
- [IRC](https://web.libera.chat/#flexget), channel `#flexget` on Libera.Chat

On IRC, messages from the other services come through a single bot. In WeeChat, the [parse_relayed_msg.pl](https://weechat.org/scripts/source/parse_relayed_msg.pl.html/) script shows who really wrote them.

## Report a bug

1. [Upgrade](Upgrade.md) to the latest version, in case the bug is already fixed.
2. Look for it among the [reported issues](https://github.com/Flexget/Flexget/issues).
3. If it isn't there, [open a new issue](https://github.com/Flexget/Flexget/issues/new/choose).

Include the smallest configuration that has the problem, the debug log of running it, and the output of `flexget debug-info`:

```bash
flexget --loglevel debug execute --tasks movies
flexget debug-info
```

Problems with the web interface have [their own list](https://github.com/Flexget/webui/issues).

Requests for new features are welcome in the same place. If you can program, you could also [make it yourself](Developers.md).
