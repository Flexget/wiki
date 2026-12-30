---
title: Synology
description: Run FlexGet on a Synology NAS.
---

# Install on a Synology NAS

## Container Manager

This uses the official Docker image, so you get new FlexGet versions as soon as they are released. It needs a NAS model that supports Container Manager, and DSM 7.2 or newer.

1. Install **Container Manager** from Package Center.
2. In File Station, create the folder `docker/flexget/config`.
3. [Create your configuration](../Install.md#2-create-a-configuration) and upload it to that folder as `config.yml`.
4. In Container Manager, open **Project** and select **Create**. Choose `docker/flexget` as the path, and create a `compose.yaml` with the contents below.
5. Go through the remaining steps to start FlexGet.

```yaml title="compose.yaml"
services:
  flexget:
    image: flexget/flexget:latest
    container_name: flexget
    command: daemon start
    restart: unless-stopped
    environment:
      TZ: Europe/Helsinki
    volumes:
      - /volume1/docker/flexget/config:/config
      - /volume1/downloads:/downloads
```

Change `/volume1/downloads` to the shared folder where downloads should go. The [Docker page](Docker.md) explains the other settings, updating and everyday commands.

## SynoCommunity package

[SynoCommunity](https://synocommunity.com/package/flexget) has a FlexGet package that installs from Package Center and also works on models without Container Manager. It is maintained by volunteers outside the FlexGet project, and new versions arrive there later.

!!! danger ""
    On 30 December 2026 the package was at version 3.22.16, which has [known security vulnerabilities](../index.md#security-bulletin). Check that the [package page](https://synocommunity.com/package/flexget) shows 3.24.0 or newer before you install it.

To install it, add the SynoCommunity package source by following the instructions on their front page, then install FlexGet from Package Center. On DSM 7 the configuration file is `/var/packages/flexget/var/config.yml`.
