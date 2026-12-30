---
title: Remove finished torrents
description: Remove torrents from Transmission after they have been seeded enough.
---

# Remove finished torrents

Removes torrents from Transmission when they are complete, and have either reached a ratio of 2 or been seeded for two weeks.

```yaml title="config.yml"
tasks:
  remove-torrents:
    from_transmission:
      host: localhost
      port: 9091
    disable:
      - seen
      - seen_info_hash
    if:
      - transmission_progress == 100 and transmission_ratio >= 2: accept
      - transmission_progress == 100 and transmission_date_done < now - timedelta(days=14): accept
    transmission:
      host: localhost
      port: 9091
      action: remove
```

- [`from_transmission`](../Plugins/from_transmission.md) creates an entry for each torrent in Transmission.
- [`disable`](../Plugins/disable.md) turns off the memory of past downloads. Without it, torrents that FlexGet added would be rejected as already seen.
- [`if`](../Plugins/if.md) accepts the torrents to remove.
- [`transmission`](../Plugins/transmission.md) removes them. The downloaded files stay on disk. To **delete the files too**, use `action: purge`.

See which torrents would go, and all the fields you can use in the conditions:

```bash
flexget --test execute --tasks remove-torrents --dump
```

## Other conditions

Keep the torrents of one tracker:

```yaml
regexp:
  reject:
    - tracker.example.com:
        from: transmission_trackers
```

Only remove torrents from one directory:

```yaml
regexp:
  reject_excluding:
    - /media/downloads/tv:
        from: transmission_downloadDir
```

For Deluge, use [`from_deluge`](../Plugins/from_deluge.md) and the `action` of [`deluge`](../Plugins/deluge.md). The fields start with `deluge_`.
