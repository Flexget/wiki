---
title: regexp_parse
---

# regexp_parse

Creates entries from any text, such as a web page or a local file, by picking out the title, URL and other fields with regular expressions.

Regular expressions break easily when a page changes, so use this plugin only when nothing more specific fits. For RSS feeds use [rss](rss.md), for links on a web page [html](html.md) and for comma-separated files [csv](csv.md).

## Example

Say `https://example.com/releases.txt` contains this:

```
Name: Some Show S01E01 720p
Link: https://example.com/dl/1.torrent
Size: 700 MB
---
Name: Some Show S01E02 720p
Link: https://example.com/dl/2.torrent
---
```

This configuration creates an entry from each block:

```yaml
tasks:
  releases:
    regexp_parse:
      source: https://example.com/releases.txt
      sections:
        - {regexp: 'Name:.*?(?=---)', flags: 'DOTALL'}
      keys:
        title:
          regexps:
            - {regexp: '(?<=Name: ).*'}
        url:
          regexps:
            - {regexp: '(?<=Link: ).*'}
        release_size:
          regexps:
            - {regexp: '(?<=Size: ).*'}
    accept_all: yes
```

The result is two entries. The second one has no `release_size`, because its block has no size.

## How it works

1. The text is read from `source`.
2. Each match of the `sections` regexps becomes a section. Without `sections`, the whole text is one section.
3. Each section creates at most one entry. For every field in `keys`, the regexps are tried in order and the field is set to the first match.
4. Sections without a `title`, a `url` or any other required field are skipped.

## Options

| Option | Description |
| --- | --- |
| `source` | **Required.** URL or path of a local file. Write the path in full, `~` does not work. For a site with basic authentication, use `https://username:password@example.com/`. |
| `keys` | **Required.** Entry fields to set, see [below](#keys). Must include `title` and `url`. |
| `sections` | List of [regexps](#regexps) which split the text into sections. The matches of all of them are used. |
| `encoding` | Text encoding of the source, such as `iso-8859-1`. By default it is detected for URLs, and `utf-8` for files. |

### Keys

Each key is the name of an entry field, either a [common one](../Entry.md) or your own. It has these options:

| Option | Description |
| --- | --- |
| `regexps` | **Required.** List of [regexps](#regexps), tried in order until one matches. |
| `required` | Set to `yes` to skip sections where this field is not found. Default is `no`. `title` and `url` are always required. |

### Regexps

Both `sections` and `regexps` are lists of items with these options:

| Option | Description |
| --- | --- |
| `regexp` | **Required.** The [Python regular expression](https://docs.python.org/3/library/re.html#regular-expression-syntax). |
| `flags` | Comma-separated list of flags, such as `'DOTALL,IGNORECASE'`. |

The most useful flags are:

| Flag | Short | Effect |
| --- | --- | --- |
| `IGNORECASE` | `I` | Upper and lower case are the same. |
| `DOTALL` | `S` | `.` matches line breaks too. Usually needed for sections of several lines. |
| `MULTILINE` | `M` | `^` and `$` match at the start and end of each line. |
| `VERBOSE` | `X` | Spaces and comments in the regexp are ignored. |

## Writing the regexps

**Match only the text you want.** A field is set to everything the regexp matches, and capture groups `( )` make no difference. To require text around the value without including it, use [lookarounds](https://www.regular-expressions.info/lookaround.html): `(?<=before)` and `(?=after)`. For example, `(?<=<b>).*?(?=</b>)` picks `Name` from `<b>Name</b>`.

**Do not use capture groups in `sections`.** With one group the section is only the text in that group, and with more the task fails. If you need to group something, use `(?: )`.

**Use `.*?` instead of `.*` in sections.** With `DOTALL`, `.*` continues to the last possible end, which makes everything one big section.

**Put regexps in single quotes.** In double quotes YAML handles the backslashes itself, and `"\d"` is an error. See [YAML](../Configuration/YAML.md).

## Fallback regexps

When the same value can appear in different forms, list several regexps. This uses the magnet link if there is one, and otherwise the torrent link:

```yaml
url:
  regexps:
    - {regexp: 'magnet:[^"]+'}
    - {regexp: 'https?://[^"]+\.torrent'}
```

## Testing

Run the task in test mode and print the entries with all their fields:

```
flexget --test execute --tasks releases --dump
```

If there are no entries, save the page to a file and use it as the `source` while you adjust the regexps. What FlexGet receives can differ from what the browser shows, because it does not run JavaScript.

To clean up the fields afterwards, use [manipulate](manipulate.md).
