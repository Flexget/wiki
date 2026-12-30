---
title: xmpp
tags: [dependencies]
---

# [Notifiers](../Notifiers.md) > XMPP

!!! success ""
    XMPP is a part of the [notifier](../Notifiers.md) plugin system.

This plugin sends messages via XMPP, has been tested on Windows 7/64 so far, sending messages to Google Hangouts recipients.

## Preparations

!!! info ""
    This plugin requires additional Python libraries. To install them, please run:

    ```bash
    pip install sleekxmpp
    ```

    **Note:** Make sure to use pip from the same python virtualenv where FlexGet is installed.

## Configuration

| Option |Type|  Description | Default |
| --- | ---| --- |---|
|**sender**|email|Sender's JID. **Required**
|**password**|text|Sender's password. **Required**
|**recipients**|email|Recipients JID. Can also be a list. **Required**

!!! warning ""
    Examples show a specifc scenario usage of the [notify](../notify.md) plugin. See its wiki for a more detailed usage exaplantion.

```yaml
notify:
  entries:
    via:
      - xmpp:
          sender: from_jid@whatever.com
          password: mypassword
          recipients: to_jid@whatever.com
```
