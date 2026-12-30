---
title: database
description: Maintain the database.
---

# flexget database

Maintains the database, which is `db-config.sqlite` next to your `config.yml`. FlexGet cleans it up by itself, so you rarely need this.

!!! danger ""
    `reset` and `reset-plugin` delete data permanently. Make a copy of the database first.

## Examples

Make the file smaller:

```bash
flexget database cleanup
flexget database vacuum
```

Clear what one plugin has stored. After this, FlexGet no longer knows what that plugin had seen:

```bash
flexget database reset-plugin series
```

## Arguments

<!-- options: database -->

### database cleanup

Make all plugins clean un-needed data from the database.


### database vacuum

Running vacuum can increase performance and decrease database size.


### database reset

Reset the entire database (DANGEROUS!).

| Argument | Description |
| --- | --- |
| `--sure` | You must use this flag to indicate you REALLY want to do this. |

### database reset-plugin

Reset the database for a specific plugin.

| Argument | Description |
| --- | --- |
| `<plugin name>` | Name of plugin to reset. |

<!-- /options -->
