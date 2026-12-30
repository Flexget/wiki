---
title: cfscraper
tags: [dependencies]
---

# Cloudflare Scraper

!!! danger ""
    This plugin has been removed from [Flexget 3.15](../UpgradeActions.md#3150-2025-02-08) onwards

This plugin requires the cloudscraper Python library. To install it, run the following command:

```cmd
pip install cloudscraper
```

When Cloudflare updates its anti-bot measures, this plugin may cease to function. Upgraded version (if available) can be installed with:

```cmd
pip install --upgrade cloudscraper
```

## Usage

Enables cloudflare scraping in a task. Useful if you are using [html](html.md) to scrape a site that utilizes Cloudflares anti-bot services.

```yaml
cfscraper: yes
```
