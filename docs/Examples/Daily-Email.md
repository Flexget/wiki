---
title: Send a daily email
description: Collect everything FlexGet downloaded into one email a day.
---

# Send a daily email

Sends one email a day that lists everything FlexGet downloaded.

```yaml title="config.yml"
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
      - Another Good Show
    download: /home/me/watch/
    digest: daily

  daily-email:
    interval: 1 day
    from_digest:
      list: daily
    disable:
      - seen
      - seen_info_hash
    accept_all: yes
    notify:
      task:
        title: "FlexGet downloaded {{ task.accepted|length }} files"
        via:
          - email:
              from: flexget@example.com
              to: me@example.com
              smtp_host: smtp.example.com
              smtp_port: 587
              smtp_tls: yes
              smtp_username: me@example.com
              smtp_password: secret
```

- [`digest`](../Plugins/digest.md) saves what the task accepted to a list called `daily`. Add the same line to every task you want in the email.
- [`from_digest`](../Plugins/from_digest.md) reads the list and empties it.
- [`interval`](../Plugins/interval.md) runs the task only once a day, however often you run FlexGet.
- [`disable`](../Plugins/disable.md) is needed because all the entries have been seen before, in the task that downloaded them.
- [`notify`](../Plugins/notify.md) sends the message. No email is sent on days without downloads.

## Get a message right away

To hear about each download when it happens, put `notify` in the download task. You can use [another service](../Plugins/Notifiers.md) in the same way as email:

```yaml title="config.yml"
tasks:
  tv:
    rss: http://example.com/tv.xml
    series:
      - My Favorite Show
    download: /home/me/watch/
    notify:
      entries:
        title: "Downloading {{ series_name }}"
        message: "{{ title }}"
        via:
          - telegram:
              bot_token: YOUR_BOT_TOKEN
              recipients:
                - username: my_username
```
