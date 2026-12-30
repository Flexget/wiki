---
title: convert_magnet
tags: [dependencies]
extra: libtorrent
library: libtorrent
---

# Convert Magnet

Simple plugin for converting magnet links to torrent files without the use of torrent caches.

## Requirements

`libtorrent` is not available for Python 3.14 or newer. If the installation fails because of that, use an older Python, for example by adding `--python 3.13` to the uv command.

## Usage

By default, the plugin will not fail entries if the conversion is unsuccessful, but setting `fail_entry_on_error: yes` will do so.

**Simple configuration**

```yaml
convert_magnet: yes|no
```

**With options**

```yaml
convert_magnet:
  timeout: n seconds|minutes
  fail_entry_on_error: yes|no
```
