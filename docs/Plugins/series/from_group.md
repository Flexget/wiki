---
title: from_group
---

## Specify group (eg. anime fansubs)

**Example:**

```yaml
series:
  - some series name:
      from_group: fansubber 1
  - another series name:
      from_group:
        - fansubber 1
        - fansubber 2
```

**Supported notations:**

*   [Group] Series
*   Series XviD-Group

To disallow certain groups use [regexp](../regexp.md) plugin to reject them.
