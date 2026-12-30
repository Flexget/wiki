---
title: Web interface
description: Turn on and use the FlexGet web interface.
---

# Web interface

With the web interface you can run tasks, see the history and the log, manage series and lists, and edit the configuration in a browser.

!!! info "The web interface is experimental"

    It doesn't replace the configuration file, and it can't do everything that the [command line](CLI.md) can. If you are new to FlexGet, [start with the configuration](Configuration.md).

## Turn it on

The web interface is part of the [daemon](Daemon.md). Add `web_server` to the top level of your configuration, next to `tasks`:

```yaml title="config.yml"
web_server: yes
```

Set a password. Ones that are easy to guess aren't accepted:

```bash
flexget web passwd "correct horse battery staple"
```

Start the daemon, or restart it if it's already running:

```bash
flexget daemon start
```

Then open `http://localhost:5050` in your browser. From another computer, use the address of the computer that runs FlexGet. The user name is `flexget`.

With Docker, you also need to publish the port. See [the Docker instructions](Install/Docker.md).

## Options

To change the defaults, list options under `web_server`:

```yaml title="config.yml"
web_server:
  bind: 127.0.0.1
  port: 8080
  base_url: /flexget
```

| Option | Default | Description |
| --- | --- | --- |
| `bind` | `0.0.0.0` | IP address to listen on. The default accepts connections from other computers, `127.0.0.1` only from the same one. |
| `port` | `5050` | Port to listen on |
| `base_url` | | Path to add to the address, for use behind a reverse proxy |
| `ssl_certificate` | | Certificate file, to use HTTPS |
| `ssl_private_key` | | Private key file of the certificate |
| `web_ui` | `yes` | Set to `no` to only have the [API](API.md) |
| `run_v1` | `no` | Also run the old web interface, at `/v1`. It is no longer developed. |

If you only want to change the port, you can write `web_server: 8080`.

!!! warning "Don't expose it to the internet as it is"

    Anyone who can log in can change your configuration, and that includes running commands on your computer. If you need access from elsewhere, use a VPN, or HTTPS through a reverse proxy.

## If you installed from source

The web interface isn't included in the [source code](Install/Source.md). If you see *Failed to load Flexget Web UI*, download it in the source directory and restart the daemon:

```bash
uv run scripts/bundle_webui.py
```

Released versions and the Docker image already have it.

## Help to improve it

The web interface has its own [repository](https://github.com/Flexget/webui) and needs React developers. See its [contribution guide](https://github.com/Flexget/webui/blob/develop/.github/CONTRIBUTING.md).
