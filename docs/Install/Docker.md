---
title: Docker
description: Run FlexGet with the official Docker image.
---

# Install with Docker

The official image includes FlexGet and the libraries for all bundled plugin extras. It is built for amd64 and arm64 and published in two places:

- [flexget/flexget](https://hub.docker.com/r/flexget/flexget) on Docker Hub
- [ghcr.io/flexget/flexget](https://github.com/flexget/flexget/pkgs/container/flexget) on GitHub

If you don't have Docker yet, [install it first](https://docs.docker.com/engine/install/).

## Set up

Create a directory for FlexGet, with this `compose.yaml` in it:

```yaml title="compose.yaml"
services:
  flexget:
    image: flexget/flexget:latest
    container_name: flexget
    command: daemon start
    restart: unless-stopped
    environment:
      TZ: Europe/Helsinki
    volumes:
      - ./config:/config
      - /path/to/downloads:/downloads
```

Change these to suit you:

- **`image`**: `latest` is the newest release. To stay on one version, see [choosing a version](#choosing-a-version).
- **`TZ`**: your [time zone name](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).
- **`/path/to/downloads`**: where downloaded files should go. FlexGet sees this directory as `/downloads`, so use that path in your configuration.

Next, [create your configuration](../Install.md#2-create-a-configuration) as `config/config.yml`. The container won't start without it.

Check the configuration, then start FlexGet:

```bash
docker compose run --rm flexget check
docker compose up -d
```

It now runs in the background, starts again after a reboot, and executes your tasks every hour. Use the [scheduler](../Plugins/Daemon/scheduler.md) to change how often. Changes to `config.yml` are picked up automatically.

## Everyday commands

Follow the log:

```bash
docker compose logs -f
```

Run all tasks now:

```bash
docker compose exec flexget flexget execute
```

## Choosing a version

| Tag | What you get |
| --- | --- |
| `latest` | The newest release |
| `X` | The newest release of one major version |
| `X.Y` | The newest fixes for one minor version |
| `X.Y.Z` | Exactly this version |
| `develop` | Unreleased code from the develop branch |

Replace the letters with numbers from the [list of releases](https://github.com/Flexget/Flexget/releases).

New minor versions sometimes need changes to your configuration. Naming one in `compose.yaml`, as `X.Y`, lets you decide when to move. Don't stay behind for long, though, because security fixes are made in new versions.

## Updating

See [Upgrade](../Upgrade.md).

## Web interface

The [web interface](/Web-UI) is experimental. To try it, enable `web_server` in your configuration and publish its port:

```yaml title="compose.yaml"
services:
  flexget:
    ports:
      - 5050:5050
```

## Additional packages

If a plugin needs a library that isn't in the image, build your own on top of it. Put this `Dockerfile` next to `compose.yaml`:

```dockerfile title="Dockerfile"
FROM flexget/flexget:latest
RUN pip install --no-cache-dir PACKAGE
```

In `compose.yaml`, replace the `image` line with `build: .` and start it with `docker compose up -d --build`. To update later, see [Upgrade](../Upgrade.md).

## Community images

These are maintained by others. Follow their own instructions.

- [linuxserver/flexget](https://hub.docker.com/r/linuxserver/flexget)
- [wiserain/flexget](https://hub.docker.com/r/wiserain/flexget)
