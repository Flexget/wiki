---
title: Upgrade
description: Upgrade FlexGet safely, and go back if something goes wrong.
---

# Upgrade FlexGet

## 1. See what changed

Check which version you have:

```bash
flexget -V
```

Then read the [upgrade actions](UpgradeActions.md) for every version newer than yours. They list the changes that may need edits to your configuration. If you are on 3.21.0, for example, read everything above that heading.

Note down your current version, in case you want to go back.

## 2. Stop FlexGet and back up

If the daemon is running, stop it:

```bash
flexget daemon stop
```

With Docker, use `docker compose stop` instead. If you run FlexGet on a schedule, make sure it doesn't start during the upgrade.

Then copy your configuration directory somewhere safe. It holds `config.yml` and the database, `db-config.sqlite`. A new version may convert the database to a format that older versions can't read, so you need this copy to go back.

## 3. Upgrade

Use the same method you installed with:

=== "uv"

    ```bash
    uv tool upgrade flexget
    ```

=== "Docker"

    If `compose.yaml` names a version instead of `latest`, change it first. Then:

    ```bash
    docker compose pull
    ```

    If you [build your own image](Install/Docker.md#additional-packages), the version is in the `Dockerfile`, and the command is `docker compose build --pull`.

=== "pip"

    With the environment activated:

    ```bash
    pip install --upgrade "flexget[locked]"
    ```

    Include any [extras](Install.md#extras-for-some-plugins) you use, such as `"flexget[locked,transmission]"`.

=== "pipx"

    ```bash
    pipx upgrade flexget
    ```

=== "Source"

    In the checkout directory:

    ```bash
    git pull
    uv tool upgrade flexget
    ```

    The second command installs any new dependencies.

The SynoCommunity package for Synology is upgraded in Package Center.

## 4. Check and start

Check that your configuration is still valid:

=== "Command line"

    ```bash
    flexget check
    ```

=== "Docker"

    ```bash
    docker compose run --rm flexget check
    ```

If it reports errors, the [upgrade actions](UpgradeActions.md) usually explain what to change.

Then start FlexGet again the way you normally do. The commands are in [Run automatically](Install/Autostart.md), and for Docker it is `docker compose up -d`.

## Going back to an earlier version

1. Stop FlexGet.
2. Install the version you noted down, in place of `VERSION`:

    === "uv"

        ```bash
        uv tool upgrade flexget==VERSION
        ```

    === "Docker"

        Change the image in `compose.yaml` to `flexget/flexget:VERSION`, then:

        ```bash
        docker compose pull
        ```

    === "pip"

        ```bash
        pip install "flexget[locked]==VERSION"
        ```

3. Restore the configuration directory from your backup.
4. Start FlexGet.

Earlier versions may have [known security vulnerabilities](index.md#security-bulletin), so treat this as temporary.

## Database errors

If an upgrade fails with an error about a plugin's database, please [report it](https://github.com/Flexget/Flexget/issues).

You can get the plugin working again by resetting its data. This permanently deletes what that plugin has stored, such as the episode history of `series`:

```bash
flexget database reset-plugin PLUGIN
```

For anything else, see [how to ask for help](Help.md).
