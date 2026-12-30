---
title: Home
hide:
  - navigation
  - toc
---

<div class="fg-hero" markdown>
<div class="fg-security" id="security-bulletin" markdown>
<div class="fg-security-head" markdown>
<div markdown>

**:material-shield-alert: Security update: upgrade to 3.24.0**
{ .fg-security-title }

Versions before 3.23.0 have vulnerabilities that allow remote code execution, and 3.24.0 fixes a further issue. All users should upgrade immediately.

</div>

[How to upgrade](/Upgrade){ .md-button }

</div>
<details markdown>
<summary>Am I affected? Details of the 4 vulnerabilities</summary>

**Server identity is not verified by the free_space and mqtt plugins** <span class="fg-fixed">Fixed in 3.24.0</span>

An attacker on the network path can impersonate the server. You are affected if you use **free_space** with the **host** option, or **mqtt** with **encrypted_communication**.

After upgrading, **free_space** needs the server in **known_hosts** or the new **host_key** option, and **mqtt** needs **broker_ca_cert** if the broker uses a self-signed certificate.

<small>2026-12-30, high severity. Reported by fazralbs.</small>

---

**Crafted file names and titles can run commands** <span class="fg-fixed">Fixed in 3.23.0</span>

Tasks that use **move**, **copy** or **symlink** without the **rename** option are the most exposed. Other configurations are affected as well.

<small>2026-12-27, high severity. Reported by Haobo Huang and Rongen Wang, NitroHex Security LLC.</small>

---

**Crafted titles can run commands through the exec plugin** <span class="fg-fixed">Fixed in 3.20.13</span>

If you use **exec**, read the plugin documentation after upgrading.

<small>2026-09-07, critical. Reported by Carlson-JLQ.</small>

---

**Crafted archives can run commands through the decompress plugin** <span class="fg-fixed">Fixed in 3.20.13</span>

<small>2026-08-24, critical. Reported by shmulc8.</small>

---

Questions? Ask in the [Forums](https://github.com/Flexget/Flexget/discussions) or [Chat](/Help#chat).

</details>
</div>

<div class="fg-hero-main" markdown>
<div class="fg-hero-text" markdown>

![FlexGet](assets/flexget.svg){ .fg-wordmark }

# FlexGet is a multipurpose automation tool for all of your media { #flexget }

Support for torrents, nzbs, podcasts, comics, TV, movies, RSS, HTML, CSV, and more.

[:material-download: Install now](/Install){ .md-button .md-button--primary } [Browse plugins](/Plugins){ .md-button }

</div>
<div class="fg-hero-example" markdown>

```yaml title="config.yml"
tasks:
  task name:
    rss: http://example.com/torrents.xml
    series:
      - pioneer one
      - some series
```

This is a complete, fully functional, configuration file! It downloads new episodes of `pioneer one` and `some series` to `~/series` using the [series](/Plugins/series) plugin.

</div>
</div>
</div>

## Important pages

<div class="fg-links" markdown>

- [:material-download: Installation guide](/Install)
- [:material-arrow-up-bold: Upgrading](/Upgrade)
- [:material-file-cog: Configuration](/Configuration)
- [:material-power-plug: Plugins](/Plugins)
- [:material-chef-hat: Examples](/Examples)
- [:material-code-braces: Developers](/Developers)
- [:material-lifebuoy: Help](/Help)
- [:material-forum: Forum](https://github.com/Flexget/Flexget/discussions)

</div>

## Features

<div class="grid cards" markdown>

-   :material-power-plug:{ .fg-icon } **Plugins**
    { .fg-feature }

    Custom [plugins support](/Plugins) to add features, and to work with sites that do not provide useful feeds.

-   :material-lan:{ .fg-icon } **Client Integration**
    { .fg-feature }

    Directly integrates with [Deluge](http://deluge-torrent.org/), [transmission](http://www.transmissionbt.com/), [uTorrent](http://www.utorrent.com/), [rTorrent](https://rakshasa.github.io/rtorrent/), [SABnzb](https://sabnzbd.org) and more.

-   :material-cogs:{ .fg-icon } **Site Integration**
    { .fg-feature }

    Manage and track your series and/or movies directly from [trakt.tv](http://trakt.tv/), [thetvdb.com](http://thetvdb.com/) or [imdb.com](http://imdb.com/).

-   :material-calendar-clock:{ .fg-icon } **Daemon Mode**
    { .fg-feature }

    You can run FlexGet in [daemon mode](/Daemon), and handle [scheduling](/Plugins/Daemon/scheduler) directly in your FlexGet config.

-   :material-file-video:{ .fg-icon } **Media**
    { .fg-feature }

    Full series and movie support with [automatic scheduling](/Plugins/Daemon/scheduler), searching, downloading and even sorting in some cases.

-   :material-web:{ .fg-icon } **Web Interface**
    { .fg-feature }

    A brand new [web interface](/Web-UI) is being developed to help with configuration and settings.

-   :material-information-variant:{ .fg-icon } **And much more...**
    { .fg-feature }

    Not built for any specific client or purpose. FlexGet can automate all kinds of content processing.

</div>

<div class="fg-columns fg-split" markdown>
<div markdown>

## How easy is it to use?

Easy configuration was a high priority when designing the application. If you have ever used command line based application you should be more than qualified. There is also experimental [Web-UI](/Web-UI) coming along (slowly).

FlexGet uses [YAML](http://en.wikipedia.org/wiki/YAML) for configuration. This may be confusing (for new users) at first, but don't be scared, FlexGet is equipped with validator that tries to guide you if you make mistakes.

For more information about how FlexGet works, check available [plugins](/Plugins) or detailed [configuration](/Configuration).

[See the examples](/Examples){ .md-button }

</div>
<div markdown>

## Chat and support

Join us for chat and discussions via your preferred chat client. See [all chat methods](/Help#chat).

For support and help use the [FlexGet Forums](https://github.com/Flexget/Flexget/discussions).

For bugs open a [GitHub issue](https://github.com/Flexget/Flexget/issues).

As we are always trying to update and expand the features of FlexGet, please refer to [UpgradeActions](/UpgradeActions) for **relevant information** and **configuration changes** before upgrading your installation.

</div>
</div>

## Get involved!

<div class="fg-columns" markdown>
<div markdown>

### Developers wanted

We're seeking new developers for [web interface](/Web-UI). Python and Typescript/React developers are all needed. Join us for chat and discussions via your preferred chat client if you are up for the task. See [all chat methods](/Help#chat).

</div>
<div markdown>

### Document

This documentation site is a wiki. If you see outdated/missing documentation, or can improve the existing documentation, go for it! If you log in to this site, editing will be enabled.

</div>
<div markdown>

### Donate

FlexGet is a community effort. The best way to contribute is to help improve the code or documentation. If you wish to contribute towards hosting costs of this website, it can be done via [GitHub Sponsors](https://github.com/sponsors/gazpachoking/).

</div>
</div>
