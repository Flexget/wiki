---
title: quality
---

# Quality

Allows specifying acceptable qualities. All other qualities will be rejected. 

**NOTE:** If you are using another plugin with it's own quality detection, i.e. [series](series.md), it might offer more functionality. Additionally mixing series quality options and quality plugin will cause weird behavior.

## Simple Usage

With the simple usage, you just specify which quality you want.

```
quality: 720p+ hdtv
```

Any valid [quality requirements](../Qualities.md#requirements) string can be used here. See [Qualities](../Qualities.md) for all possible values and [how releases are detected](../Qualities.md#how-releases-are-detected).

You can also use a list form to specify multiple quality requirement strings that are acceptable. In this case, only entries that do not match at least one of the quality strings will be rejected.

```
quality:
  - 720p hdtv
  - 1080p webdl
```
