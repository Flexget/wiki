---
title: web
description: Manage access to the web interface and API.
---

# flexget web

Sets the password and token for the [web interface](../Web-UI.md) and [API](/API). The user name is `flexget`.

Set a password. Ones that are easy to guess aren't accepted:

```bash
flexget web passwd "correct horse battery staple"
```

Other programs use a token instead of the password. A new token replaces the old one:

```bash
flexget web showtoken
flexget web gentoken
```

## Arguments

<!-- options: web -->

### web passwd

Change password for web server.

| Argument | Description |
| --- | --- |
| `<new password>` | New Password. |

### web gentoken

Generate a new api token.


### web showtoken

Show api token.

<!-- /options -->
