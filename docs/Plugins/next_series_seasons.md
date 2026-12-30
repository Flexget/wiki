---
title: next_series_seasons
---

# Next Series Seasons

Creates an [Entry](/Entry) for the next season needed in each series you have configured in the [series](series.md) plugin (intended to be used with the [discover](discover.md) plugin). You must have one of either [series](series.md) or [configure_series](configure_series.md)  configured in the same task for this to work. 

If FlexGet has not seen the series for some time and is locked to specific episode numbering scheme, or if the series is not explicitly configured to some format via [begin](series/begin.md) or [identified_by](series/identified_by.md), `next_series_seasons` can not guess which season to emit.

Note that searching for season packs can produce episode results, depending on the search site. If you only want to accept season packs, set `season_packs: only` in your series configuration. For more information see the `series` [season_packs](series/season_packs.md) option.

### Quality upgrades

Once one quality has been successfully downloaded that season is never created again. This means that [discover](discover.md) with `next_series_seasons` does not currently work with quality upgrades.

## Plugin Settings

Currently the following settings are supported:

| Option| Description |
| --- | --- |
| **from_start** | Start emitting seasons from the start of a show (season 1) or the series `begin` season |
| **backfill** | Emit any missing previous seasons back to the series `begin` season |
| **threshold** | Only emit seasons where `threshold` or less episodes have already been downloaded |

### New series

If you would like to start every show automatically without setting the begin episode, you can configure `next_series_seasons` like this:

```yaml
next_series_seasons:
  from_start: yes
```

**NOTE**: This requires the [series](series.md) option [identified_by](series/identified_by.md) to be present and set to `ep`.

### Backfill

If you want flexget to attempt to retrieve any episodes you're missing from any season, you can configure `next_series_seasons` like this:

```yaml
next_series_seasons:
  backfill: yes
```

**NOTE**: Along with this setting, you must also set the [series](series.md)  option [tracking](series/tracking.md) to `backfill`, or `series` will reject the emitted seasons as being too far in the past.

## Examples

### Manually specify begin in configuration

```yaml
discover:
  what:
    - next_series_seasons: yes
  from:
    - torrentz: verified
series:
  - my show:
      begin: S01E01
      season_packs: yes
  - other show:
      begin: S03E01
      season_packs: yes
```

### Group configuration with backfill

```yaml
discover:
  what:
    - next_series_seasons:
        from_start: yes
        backfill: yes
  from:
    - torrentz: verified
series:
  settings:
    shows:
      identified_by: ep
      tracking: backfill
      season_packs: yes
  shows:
    - my show
    - other show
```
