---
title: pip
description: Install FlexGet with pip in a virtual environment.
---

# Install with pip

Use this if you prefer to manage Python yourself. Otherwise [uv](../Install.md) does the same with fewer steps.

You need Python 3.11 or newer. Check with `python3 --version`.

## Install

Create a virtual environment and install FlexGet in it:

=== "Linux"

    ```bash
    python3 -m venv ~/flexget
    ~/flexget/bin/pip install "flexget[locked]"
    ```

    If the first command fails on Debian or Ubuntu, run `sudo apt install python3-venv` and try again.

=== "macOS"

    The Python that comes with macOS is too old, so install a newer one with [Homebrew](https://brew.sh/):

    ```bash
    brew install python
    python3 -m venv ~/flexget
    ~/flexget/bin/pip install "flexget[locked]"
    ```

=== "Windows"

    Install Python from [python.org](https://www.python.org/downloads/), then in PowerShell:

    ```powershell
    py -m venv $HOME\flexget-venv
    & $HOME\flexget-venv\Scripts\pip install "flexget[locked]"
    ```

FlexGet is now `~/flexget/bin/flexget`, or `flexget-venv\Scripts\flexget.exe` on Windows. Activate the environment to use it as just `flexget` in the current terminal:

=== "Linux and macOS"

    ```bash
    source ~/flexget/bin/activate
    ```

=== "Windows"

    ```powershell
    & $HOME\flexget-venv\Scripts\Activate.ps1
    ```

Continue with [creating a configuration](../Install.md#2-create-a-configuration). [Extras](../Install.md#extras-for-some-plugins) work the same way as with uv, using `pip install` in the environment.

### pipx

[pipx](https://pipx.pypa.io/) creates the environment for you:

```bash
pipx install "flexget[locked]"
```

Add other libraries with `pipx inject flexget PACKAGE`.

## Updating

See [Upgrade](../Upgrade.md).

## Problems

### Command not found

The environment isn't active in this terminal. Activate it, or use the full path to `flexget`. Scheduled jobs always need the full path.

### externally-managed-environment

You are installing to the operating system's own Python, which Linux distributions and Homebrew protect. Use a virtual environment as shown above.

### Errors after changing the Python version

An environment stops working when the Python it was made with is removed or replaced. Delete the `~/flexget` directory and install again. Your configuration isn't stored there.

### A plugin with the same name is already registered

Files from an earlier version were left behind. Delete the environment and install again.
