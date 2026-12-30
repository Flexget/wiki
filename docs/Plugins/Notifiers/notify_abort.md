---
title: notify_abort
---

# Notify Abort

!!! danger ""
    Plugin Replaced!

This plugin was replaced with [notify](../notify.md) in v2.9.0.

The below information is stored for archival purposes and can no longer be used with FlexGet.

## Archived information

Sends a notification to [notifer](../Notifiers.md) plugins on task aborts.

### Config:

| Options |Type|  Description | Default |
| --- | ---| --- |---|
|**to**|list|List of at least one notifer plugins, the same plugin can be used

### Usage:

```yaml
tasks:
  download_task:
    rss: http://stuff.com
    accept_all: yes
    download: /downloads/
    notify_abort:
      to:
        - pushover:
            user_key: user_key
```

This will send a notification using the following defaults:  
`title` -  `Task {{ task_name }} has aborted!`  
`message` - `Reason: {{ task.abort_reason }}`

You could also use `notify_abort` in a global template as such:

```yaml
templates:
  global:
    notify_abort:
      to:
        - pushover:
            user_key: user_key
```

Doing this will let you be notified of any task abort.
