---
title: check_subtitles
extra: subliminal
library: subliminal
---

# Check subtitles

Set the **subtitles** field on all [entries](/Entry) about local files having subtitles. The field is a list of available languages.

## Requirements

### Example

```
check_subs:
    filesystem:
      path:
        - D:\Media\Incoming\series
      regexp: '.*\.(avi|mkv|mp4)$'
      recursive: yes
    check_subtitles: yes
    if:
      - "subtitles and 'ita' in subtitles": accept
```
