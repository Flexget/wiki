---
title: toast
---

# Toast

!!! success ""
    Toast is a part of the [notifier](../Notifiers.md) plugin system.

**`Requirement:`**
Either:

-   Must have a notification system like dbus for linux operating systems. Has been tested on Ubuntu 12.04 only!
-   Preliminary support for Windows notifications. Not heavily tested yet.

## Configuration

| Option |Type|  Description | Default |
| --- | ---| --- |---|
|timeout|numeric|Number of seconds to display notification|`4`

**Examples:**

!!! warning ""
    Examples show a specifc scenario usage of the [notify](../notify.md) plugin. See its wiki for a more detailed usage exaplantion.

**Basic:**

```yaml
notify:
  task:
    via:
      - toast: yes
```

**With timeout:**

```yaml
notify:
  task:
    via:
      - toast:
          timeout: 5
```

!!! warning ""
    <strong>Warning!</strong> Please ensure you have a notification system on your distribution before enabling this option.
