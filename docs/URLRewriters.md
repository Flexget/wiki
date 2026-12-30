---
title: URL rewriters
description: How FlexGet turns links to web pages into download links.
---

# URL rewriters

Many feeds link to a web page about the download, instead of the file itself. A URL rewriter turns such a link into the real download link.

This happens automatically. When an accepted [entry](Entry.md) points to a page of a supported site, FlexGet works out the download link before passing the entry on. You don't have to configure anything.

To see which sites are supported:

```bash
flexget plugins --interface urlrewriter
```

A few of them need settings, such as a login. Those have a page under [Plugins](Plugins.md).

## Other sites

If the download link looks almost like the link to the page, you can describe the change with the [`urlrewrite`](Plugins/urlrewrite.md) plugin:

```yaml
urlrewrite:
  example:
    regexp: 'http://example.com/details/(?P<id>\d+)'
    format: 'http://example.com/download/\g<id>.torrent'
```

If the link has to be read from the page, the site needs a plugin of its own. You can [write one](Developers/Plugin.md#support-a-site) in a few lines of Python.
