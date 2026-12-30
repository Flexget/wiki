---
title: From source
description: Run FlexGet from a Git checkout.
---

# Install from source

This is how FlexGet is developed. Use it to work on FlexGet, or to try changes before they are released. You need Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Install

```bash
git clone https://github.com/Flexget/Flexget.git ~/flexget-dev
cd ~/flexget-dev
uv tool install --editable .
```

The `flexget` command now works in any directory and runs the code in your checkout. With `--editable`, changes you make to the code take effect the next time FlexGet starts.

This replaces a FlexGet you installed earlier with uv. To return to the released version, uninstall first:

```bash
uv tool uninstall flexget
uv tool install "flexget[locked]"
```

Continue with [creating a configuration](../Install.md#2-create-a-configuration).

## Libraries for plugins

The [extras](../Install.md#extras-for-some-plugins) are only available in released versions. From source, add the libraries your plugins need by package name:

```bash
uv tool install --editable . --with transmission-rpc
```

Repeat `--with` for each one. Later upgrades keep them.

## Updating

See [Upgrade](../Upgrade.md).

## Contribute

To run the tests you also need the development environment, which `uv sync` creates in the checkout directory. To improve FlexGet or add a plugin, continue to the [contribution guide](/Contribute).
