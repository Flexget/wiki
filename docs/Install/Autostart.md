---
title: Run automatically
description: Start FlexGet with your computer, or run it on a schedule.
---

# Run FlexGet automatically

Get your tasks working with `flexget execute` before you automate them. With Docker you can skip this page, because the container already does it.

There are two ways:

- **Daemon** (recommended): FlexGet stays running and executes your tasks every hour. The [scheduler](../Plugins/Daemon/scheduler.md) in your configuration changes when each task runs.
- **Scheduled runs**: the operating system starts FlexGet at set times, and it exits when done.

Use one, not both.

## Before you start

You need the full path to FlexGet:

=== "Linux and macOS"

    ```bash
    which flexget
    ```

    The examples use `/home/me/.local/bin/flexget`. Replace it with what this prints.

=== "Windows"

    ```powershell
    (Get-Command flexget-headless).Source
    ```

    `flexget-headless` is the same program without a console window.

Run FlexGet as your normal user, not as root or an administrator.

## Linux

### Daemon with systemd

This works on nearly all current distributions. Create the file:

```ini title="~/.config/systemd/user/flexget.service"
[Unit]
Description=FlexGet

[Service]
ExecStart=/home/me/.local/bin/flexget daemon start
Restart=on-failure

[Install]
WantedBy=default.target
```

Start it now and at every login:

```bash
systemctl --user daemon-reload
systemctl --user enable --now flexget
```

On a server, also let it start at boot without anyone logging in:

```bash
sudo loginctl enable-linger $USER
```

Check on it, read its log, or restart it after an update:

```bash
systemctl --user status flexget
journalctl --user -u flexget
systemctl --user restart flexget
```

### Scheduled runs with cron

Open your own crontab with `crontab -e` and add:

```cron
@hourly /home/me/.local/bin/flexget --cron execute
```

`*/30 * * * *` in place of `@hourly` runs it every 30 minutes. Avoid shorter intervals, since some sites block clients that ask too often.

On systems without systemd, cron can start the daemon instead:

```cron
@reboot /home/me/.local/bin/flexget daemon start -d
```

## macOS

A launch agent starts the daemon when you log in. Create this file, with your own user name in the path:

```xml title="~/Library/LaunchAgents/com.flexget.plist"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.flexget</string>
  <key>ProgramArguments</key>
  <array>
    <string>/Users/me/.local/bin/flexget</string>
    <string>daemon</string>
    <string>start</string>
  </array>
  <key>RunAtLoad</key>
  <true/>
</dict>
</plist>
```

Load it:

```bash
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.flexget.plist
```

Restart it after an update, or remove it:

```bash
launchctl kickstart -k gui/$(id -u)/com.flexget
launchctl bootout gui/$(id -u)/com.flexget
```

## Windows

Task Scheduler can do either.

1. Open **Task Scheduler** from the Start menu and select **Create Basic Task**.
2. Name it `FlexGet`.
3. Choose the trigger: **When I log on** for the daemon, or **Daily** for scheduled runs.
4. Choose **Start a program**. In **Program/script**, enter the full path to `flexget-headless.exe`.
5. In **Add arguments**, enter `daemon start` for the daemon, or `--cron execute` for scheduled runs.
6. Select **Finish**, then open the task's **Properties**:
    - For the daemon, clear **Stop the task if it runs longer than** on the **Settings** tab. Otherwise Windows ends it after three days.
    - For scheduled runs, edit the trigger on the **Triggers** tab and set **Repeat task every** to 1 hour, for a duration of 1 day.

Right-click the task and select **Run** to start it right away.

## Check that it works

Ask the daemon:

```bash
flexget daemon status
```

For scheduled runs, look for new lines in `flexget.log`, next to your `config.yml`.

While the daemon is running:

- Changes to `config.yml` are picked up automatically.
- `flexget execute` still works, and hands the job to the daemon.
- `flexget daemon stop` stops it.

The [daemon page](/Daemon) has more details.
