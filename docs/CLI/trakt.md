---
title: trakt
description: Connect FlexGet to your Trakt account.
---

# flexget trakt

Trakt plugins need access to your account to read private lists or to change any list. This command gives them that access. You don't need it for public lists.

## Connect an account

```bash
flexget trakt auth myaccount
```

Open the address it shows, and enter the code there. The command waits until you have done so. If something goes wrong, run it again.

`myaccount` is only a name for use in your configuration, but choosing your Trakt user name avoids confusion. Use it in the `account` option of plugins such as [`trakt_list`](../Plugins/List/trakt_list.md) and [`trakt_lookup`](../Plugins/trakt_lookup.md):

```yaml
trakt_list:
  account: myaccount
  list: watchlist
  type: shows
```

These plugins also have a `username` option. It selects whose lists to read, and is only needed for someone else's.

FlexGet renews the access when it expires.

## Remove an account

```bash
flexget trakt delete myaccount
```

This only removes it from FlexGet. To revoke the access as well, go to your [authorized applications](https://trakt.tv/oauth/authorized_applications) on Trakt.

## Arguments

<!-- options: trakt -->

### trakt auth

Authorize Flexget to access your Trakt.tv account.

| Argument | Description |
| --- | --- |
| `<account>` | Local identifier which should be used in your config to refer these credentials. |
| `[<pin>]` | Get this by authorizing FlexGet to use your trakt account at https://trakt.tv/pin/346. WARNING: DEPRECATED. |

### trakt list

List expiration date for Flexget authorization(s) (don't worry, they will automatically refresh when expired).

| Argument | Description |
| --- | --- |
| `[<account>]` | Local identifier which should be used in your config to refer these credentials. |

Supports [output styles](../CLI.md#output-styles).

### trakt refresh

Manually refresh your access token associated with your --account &lt;name>.

| Argument | Description |
| --- | --- |
| `<account>` | Local identifier which should be used in your config to refer these credentials. |

### trakt delete

Delete the specified &lt;account> name from local database.

| Argument | Description |
| --- | --- |
| `<account>` | Local identifier which should be used in your config to refer these credentials. |

<!-- /options -->
