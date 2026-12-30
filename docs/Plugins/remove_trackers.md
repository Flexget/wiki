---
title: remove_trackers
---

# Remove Trackers

Removes trackers from torrent files using regexp matching. Also works on magnet urls.

### Example

```
remove_trackers:
  - moviex
```

This will remove all trackers that contain text moviex in their url.  
TIP: You can use a [template](template.md) named `global` to enable this in all tasks.
