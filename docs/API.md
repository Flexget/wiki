---
title: API
description: Control FlexGet from other programs over HTTP.
---

# API

FlexGet has a JSON API for controlling it from other programs. The [web interface](Web-UI.md) uses the same one.

## Turn it on

The API is part of the [daemon](Daemon.md). Add `web_server` to the top level of your configuration, next to `tasks`:

```yaml title="config.yml"
web_server:
  bind: 127.0.0.1
  port: 5050
  web_ui: no
```

- `bind: 127.0.0.1` only accepts connections from the same computer. The default, `0.0.0.0`, accepts them from anywhere.
- `web_ui: no` leaves out the web interface.

Start the daemon:

```bash
flexget daemon start
```

!!! warning "Don't expose it to the internet as it is"

    Anyone who can log in can change your configuration, and that includes running commands on your computer. If you need access from elsewhere, use a VPN, or HTTPS through a reverse proxy.

## Log in

Programs identify themselves with a token. To see yours:

```bash
flexget web showtoken
```

Send it in the `Authorization` header of every request:

```bash
curl -H "Authorization: Token YOUR_TOKEN" http://localhost:5050/api/tasks/
```

If the token leaks, make a new one with `flexget web gentoken`. The old one stops working.

You can also log in with a cookie, as the web interface does. [Set a password](CLI/web.md), then send it to `/api/auth/login/`. The user name is `flexget`.

```bash
curl -c cookies.txt -H "Content-Type: application/json" \
  -d '{"username": "flexget", "password": "YOUR_PASSWORD"}' \
  http://localhost:5050/api/auth/login/
```

## See what it can do

While the daemon runs, all the endpoints are described at `http://localhost:5050/api/`. You can try them on that page too, after logging in.

For example, this runs a task:

```bash
curl -H "Authorization: Token YOUR_TOKEN" -H "Content-Type: application/json" \
  -d '{"tasks": ["movies"]}' \
  http://localhost:5050/api/tasks/execute/
```

!!! warning "Changing tasks removes your comments"

    Adding, changing or deleting a task through `/api/tasks/` rewrites `config.yml`. The tasks still work, but comments and formatting are lost. FlexGet makes a backup of the file first.

## Long lists

Endpoints that return long lists, such as `/api/history/` and `/api/series/`, return one page at a time. Choose what you get with these parameters:

| Parameter | Description |
| --- | --- |
| `page` | Page number, starting from 1 |
| `per_page` | Results on each page. The default is 50 and the maximum 100. |
| `sort_by` | Field to sort by, if the endpoint supports it |
| `order` | `desc` (default) or `asc` |

The response has these headers:

| Header | Description |
| --- | --- |
| `Total-Count` | Number of results on all pages |
| `Count` | Number of results on this page |
| `Link` | Addresses of the `next`, `prev` and `last` page, [as on GitHub](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) |

## Caching and versions

Responses to `GET` requests have an `ETag` header. Send its value back in `If-None-Match`, and you get an empty `304` response if nothing has changed.

The `API-Version` header tells the version of the API, which is separate from the version of FlexGet.
