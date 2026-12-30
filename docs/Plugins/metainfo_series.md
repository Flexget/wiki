---
title: metainfo_series
---

# Metainfo Series

Adds series metainfo fields to entries.

__```NOTE```__ This does not need to be used (and may cause problems) in a task if you are already using any of the series filtering plugins, ([series](series.md), [configure_series](configure_series.md), [all_series](all_series.md) or [series_premiere](series_premiere.md).) They already provide this information.

### Syntax

```yaml
metainfo_series: yes
```

This will add the following fields to an entry:

*   id (eg: `Cool Series S01E01`)
*   proper
*   proper_count
*   release_group
*   series_episode
*   series_episodes
*   series_guessed
*   series_id
*   series_id_type
*   series_name
*   series_parser
*   series_season
