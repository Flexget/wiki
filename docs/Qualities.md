---
title: Qualities
---

# Qualities

Qualities are split into five separate categories: resolution, source, codec, color range and audio. Any given release can have a value in all five of these categories. Here are all of the values within each category, listed with highest value at the top:

<!--
To update this table, you can run `flexget wiki-qualities` which will output the markdown to paste here.
-->

| Resolution | Source    | Codec | Color Range | Audio  |
|------------|-----------|-------|-------------|--------|
| 2160p      | bluray    | av1   | hybrid_hdr  | truehd |
| 1080p      | remux     | h265  | dolbyvision | dtshd  |
| 1080i      | dvdrip    | vp9   | hdrplus     | dts    |
| 720p       | webdl     | h264  | hdr         | flac   |
| 720i       | hdtv      | nvenc | 10bit       | dd+5.1 |
| hr         | webrip    | xvid  | 8bit        | ac3    |
| 576p       | bdscr     | divx  |             | dd5.1  |
| 540p       | dvdscr    |       |             | aac    |
| 480p       | sdtv      |       |             | mp3    |
| 368p       | dsr       |       |             |        |
| 360p       | tvrip     |       |             |        |
|            | preair    |       |             |        |
|            | ppvrip    |       |             |        |
|            | hdrip     |       |             |        |
|            | r5        |       |             |        |
|            | tc        |       |             |        |
|            | ts        |       |             |        |
|            | cam       |       |             |        |
|            | workprint |       |             |        |

### How releases are detected

The quality is detected from the release name. Some values have names that differ from what is used in releases:

| Category    | Value         | Release name contains, for example                  |
|-------------|---------------|-----------------------------------------------------|
| Color Range | `hybrid_hdr`  | More than one HDR format: `DV.HDR`, `DV.HDR10+`     |
| Color Range | `dolbyvision` | `DV`, `DoVi`, `Dolby.Vision`                        |
| Color Range | `hdrplus`     | `HDR10+`, `HDR10Plus`, `HDR10P`                     |
| Color Range | `hdr`         | `HDR`, `HDR10`                                      |
| Color Range | `10bit`       | `10bit`, `Hi10P`                                    |
| Color Range | `8bit`        | `8bit`, `SDR`                                       |
| Audio       | `dd+5.1`      | `DDP5.1`, `DD+5.1`, `DDPA5.1`, `DDP5.1.Atmos`       |
| Audio       | `dd5.1`       | `DD5.1`                                             |

Other channel counts, such as `DD2.0` and `DDP7.1`, are also detected as `dd5.1` and `dd+5.1`, but not when using the `guessit` [parser](Plugins/parsing.md).

## Requirements

In your config, you are not limited to specifying a single quality you want, you can specify individual values, or ranges, in all five categories. Any category you do not specify in your requirements implies that any value is ok for that category.

**Ranges:**
To specify a range in a given category, write the lower and upper bound, with a dash in between. Note that a range must be between two items of the same category (in the same column above.) Examples:

```
720p-1080p
hdtv-bluray
```

**Open ended range:**
If you would just like to specify a lower bound on the category, you can follow it with a plus. Examples:

```
480p+
tvrip+
```

If you would like to place just an upper bound, this is also possible with the <= symbol.

```
<=720p
<=bluray
```

**Discrete values:**
If you would like to specify one value, multiple acceptable values for a category, but nothing inbetween them, you can use a pipe to join them. The pipe essentially means 'or'. Examples:

```
720p
sdtv|hdtv
dd5.1|dts|aac
```

**Disallowing values:**
If you just want to block certain values from being acceptable, you can prefix them with an exclamation mark. Examples:

```
!dts
!cam
!10bit
```

### Putting it together

So, any time a quality (range) needs to be specified in the config, you can combine these techniques to define the acceptable values for each category. If your quality string starts with a symbol, instead of a letter or number, you have to place quotes around the whole thing. Here are some examples of complete quality requirements that could be used in your config:

```
hdtv
720p
720p hdtv+
360p-720p hdtv divx|xvid
360p !dts
"!h264 !dts"
"<=720p"
```

!!! info ""
    **NOTE:** Requirement strings that begin with a symbol need to be quoted, as in the above examples.

### Common Requirements

There has been some confusion as to how to use this new system to specify some common release types, here are some examples.

**Standard HDTV Release**
If you want to only download 'standard' HDTV releases, you also have to specify a resolution requirement, so that your filter does not include 720p HDTV releases as well: `hdtv <720p`

**HDR Release**
Use `hdr+` to accept any HDR release. Just `hdr` does not accept `hdrplus`, `dolbyvision` or `hybrid_hdr`.

If your device does not support Dolby Vision, use `hdr|hdrplus|hybrid_hdr`. This leaves out releases that only have Dolby Vision, but accepts those that have another HDR format as well.

**Audio**
If you require a value and the release name does not mention that category at all, the release is not accepted. Only exclusions such as `!dts` allow it. For example `2160p dd5.1+` does not accept `Show.S01E01.2160p.WEB.H265-GROUP`, whatever audio it really has.

**720p Release**
Just using `720p` as the requirement will work out well in most cases, but you may also want to also exclude things like preair releases. In this case you can make a minimum source requirement in addition to the resolution requirement: `720p hdtv+`
