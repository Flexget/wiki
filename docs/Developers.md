---
title: Developers
description: Contribute to FlexGet, write your own plugins and use the API.
---

# Developers

FlexGet is written in Python and developed by volunteers on [GitHub](https://github.com/Flexget/Flexget). Help is always welcome, and not all of it is programming.

- **[Write a plugin](Developers/Plugin.md)**: add a feature or a site for yourself, or for everyone
- **[Use the API](API.md)**: control FlexGet from another program
- **[Contributor guide](https://flexget.readthedocs.io/en/latest/contributor/)**: everything about working on FlexGet itself, from setting up Git to making releases

## Ways to help

- [Report a bug](Help.md#report-a-bug).
- Improve this documentation, in the [wiki repository](https://github.com/Flexget/wiki). Even telling us what was confusing is useful.
- Fix a bug, or add a plugin.
- Work on the [web interface](https://github.com/Flexget/webui), which is made with React.

If you have a question or an idea, ask in the [chat](Help.md#chat) or on the [forum](https://github.com/Flexget/Flexget/discussions).

## Set up a development environment

You need Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). Fork the repository on GitHub, then get your copy:

```bash
git clone https://github.com/YOUR_USERNAME/Flexget
cd Flexget
uv sync
uv run prek install
```

`uv sync` installs FlexGet and the development tools in `.venv`. [`prek`](https://github.com/j178/prek) is a faster replacement for `pre-commit`. It checks your changes on every commit.

Put `uv run` before a command to use this environment:

```bash
uv run flexget --version
```

Use a separate configuration for development, so you don't disturb your real one:

```bash
uv run flexget -c ~/flexget-dev/config.yml --test execute
```

Some plugins and their tests need more libraries. `uv sync --group all` installs all of them.

## Run the tests

```bash
uv run pytest -n logical --dist loadgroup
```

This runs all the tests in parallel. While you work, run only the ones for your change:

```bash
uv run pytest tests/test_regexp.py
```

The contributor guide explains [how to write tests](https://flexget.readthedocs.io/en/latest/contributor/Topic%20guides/Running%20and%20writing%20tests.html), including ones that use the network.

## Send a pull request

1. Make a branch from `develop`, and send the pull request to `develop`.
2. Include a test that fails without your change.
3. Explain what you fixed or added. If users have to change their configuration, say how. It will be added to the [upgrade actions](UpgradeActions.md).
4. Keep separate ideas in separate pull requests. Small ones are reviewed sooner.

You can open an unfinished pull request as a draft to get early feedback.

### Get into the changelog

The [changelog](ChangeLog.md) is generated from commit messages. Start the message with a tag, followed by the name of the plugin:

```text
[fix] series - accept specials when begin is set
```

| Tag | Section |
| --- | --- |
| `[add]` | Added |
| `[change]` | Changed |
| `[fix]` | Fixed |
| `[deprecate]` | Deprecated |
| `[remove]` | Removed |

Commits without a tag are left out, which is right for changes that users don't notice.

## Debug

See everything that FlexGet does while running one task:

```bash
flexget --loglevel debug execute --tasks movies
```

To stop at a certain line and look around, add `breakpoint()` to the code.

To find out what is slow, use the [`--profile`](CLI.md#general-options) option with a file name. The file is saved next to your configuration, and Python can show what took the most time:

```bash
flexget --profile flexget.profile execute --tasks movies
cd ~/.flexget
printf 'sort cumtime\nstats 30\n' | python3 -m pstats flexget.profile
```

## Document your change

The documentation is in the [wiki repository](https://github.com/Flexget/wiki), so a new plugin or option needs a second pull request there. Add a line with the number of your FlexGet pull request to its description:

```text
Depends-on: Flexget/Flexget#1234
```

It is then merged automatically after your change has been released. Pull requests from forks must be approved first, and drafts are never merged.
