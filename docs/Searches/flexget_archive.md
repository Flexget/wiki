---
title: FlexGet archive
description: Search the entries FlexGet has archived.
---

# FlexGet archive

Searches the entries that the [`archive`](../Plugins/archive.md) plugin has saved. You can also search them [on the command line](../CLI/archive.md).

```yaml
from:
  - flexget_archive: yes
```

To search only entries with certain tags, list the tags:

```yaml
from:
  - flexget_archive: [torrent, tv]
```
