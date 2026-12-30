---
title: from_transmission
tags: [dependencies]
extra: transmission
library: transmission-rpc
---

# From Transmission

This plugin creates an entry for each item you have loaded in transmission.

## Requirements

## Options

| **Name** | **Info** | **Description** |
| --- | --- | --- |
| host | Text | Where transmission is listening (default: localhost) |
| port | Number | Connected port (default: 9091) |
| netrc | File |  |
| username | Text |  |
| password | Text |  |
| only_complete | [yes\|no] | If this is enabled, only completed torrents, which have also finished their seeding requirements will have entries created. |

**Example:**

```
from_transmission:
  host: localhost
  port: 9091
  username: myusername
  password: mypassword
```
