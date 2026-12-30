---
title: require_field
---

# Require field

This plugin will reject any [entries](/Entry) that do not have the specified [fields](/Entry#known-fields). Also rejects if specified field is present, but is an empty string.

**Example:**

This example rejects entries without an IMDB id. Enable [imdb_lookup](imdb_lookup.md) on the task to look up the ids.

```
require_field: imdb_id
```

**Example:**

This example will reject entries that do not have parsed series information.

```
require_field:
  - series_name
  - series_season
  - series_episode
```
