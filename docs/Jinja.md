---
title: Templating
description: Build values from entry fields with Jinja templates.
---

# Templating

Many options can be built from the [fields of each entry](Entry.md), such as a download path that contains the name of the series. FlexGet uses the [Jinja](https://jinja.palletsprojects.com/en/stable/templates/) template language for this. You don't need it for a simple configuration.

This isn't the same as the [`template`](Plugins/template.md) plugin, which shares settings between tasks.

## Basics

Put a field name between `{{` and `}}`, and the whole value in quotes:

```yaml
set:
  path: "/home/me/tv/{{ series_name }}/Season {{ series_season }}"
```

Filters change the value. They are added after a `|`:

```yaml
set:
  content_filename: "{{ series_name|replace(' ', '.') }}.{{ series_id }}.{{ quality|upper }}{% if proper %}-proper{% endif %}"
```

This makes names like `The.Show.S02E03.HDTV` and `Other.Show.S02E04.720P-proper`.

The [`if`](Plugins/if.md) plugin uses the same language for its conditions, without the braces:

```yaml
if:
  - imdb_score > 7 and imdb_votes > 1000: accept
```

To see which fields your entries have and what they contain, run:

```bash
flexget --test execute --tasks TASK --dump eval
```

## When a field is missing

Using a field that an entry doesn't have is an error. With [`set`](Plugins/set.md), the field you were setting is then left empty. Give a default value to avoid this:

```yaml
set:
  path: "/home/me/movies/{{ movie_name|default(title) }}"
```

In FlexGet, `default` is also used when the field exists but is empty.

## Dates and times

These are available in addition to the entry's fields:

| Name | Value |
| --- | --- |
| `now` | The current local time |
| `utcnow` | The current time in UTC |
| `timedelta(...)`, `duration(...)` | A length of time, such as `timedelta(days=7)` |

This rejects items published over a week ago:

```yaml
if:
  - rss_pubdate < now - timedelta(days=7): reject
```

Dates in entry fields are [pendulum](https://pendulum.eustace.io/docs/) objects, so you can use its methods, for example `{{ rss_pubdate.diff_for_humans() }}`.

## Filters

You can use all of [Jinja's own filters](https://jinja.palletsprojects.com/en/stable/templates/#list-of-builtin-filters), and these from FlexGet. The command `flexget jinja-filters` lists everything in your version.

### Text

| Filter | Result |
| --- | --- |
| `asciify` | Letters without accents: `à` becomes `a` |
| `strip_symbols` | Only letters, numbers and single spaces. The symbols `()-_[].` become spaces and others are removed. |
| `re_replace(pattern, replacement)` | Text with every match of a regular expression replaced |
| `re_search(pattern)` | The part that matches a regular expression, or nothing. Upper and lower case are treated the same. |
| `strip_year` | A title without the year at its end |
| `get_year` | The year at the end of a title |
| `default(value)` | `value`, if the field is missing or empty |
| `shell_quote` | Text that is safe to use as one argument in a shell command |

`re_replace` treats upper and lower case as different, unless the pattern starts with `(?i)`. In the replacement, `\g<1>` stands for the first captured group:

```yaml
set:
  title: '{{ title|re_replace("(?i)^(.*) uncut", "\g<1>") }}'
```

### Numbers and sizes

| Filter | Result |
| --- | --- |
| `pad(width)` | A number padded with zeros: `5` becomes `005` with `pad(3)` |
| `format_number(places)` | A number formatted for the system's language, with an optional number of decimals |
| `format_size(si=false)` | Bytes as a readable size, such as `1.3 GiB` |
| `parse_size(si=false)` | A readable size, such as `3 GB`, as bytes. With `si=true`, 1 KB is 1000 bytes instead of 1024. |

### Dates

| Filter | Result |
| --- | --- |
| `parsedate` | Text converted to a date |
| `formatdate(format)` | A date as text, using [strftime codes](https://strftime.org/) |
| `to_date` | Only the date from a date and time |
| `date_suffix` | A date with an English ordinal: `2026-12-03` becomes `2026-12-03rd` |

### Paths

The examples use `/tv/show.mkv`.

| Filter | Result |
| --- | --- |
| `pathbase` | File name: `show.mkv` |
| `pathname` | File name without the extension: `show` |
| `pathext` | Extension: `.mkv` |
| `pathdir` | Directory: `/tv` |
| `pathscrub(os)` | Path without characters that the system doesn't allow. Rarely needed, since the [`pathscrub`](Plugins/pathscrub.md) plugin does it automatically. |

This names a file after the entry's title and keeps the extension:

```yaml
set:
  filename: "{{ title }}{{ filename|pathext }}"
```

## Tests

FlexGet adds these to [Jinja's own tests](https://jinja.palletsprojects.com/en/stable/templates/#list-of-builtin-tests):

| Test | True when |
| --- | --- |
| `is fs_file` | The path is an existing file |
| `is fs_dir` | The path is an existing directory |
| `is fs_link` | The path is an existing symbolic link |

```yaml
if:
  - ("/downloads/incomplete/" ~ title) is fs_file: reject
```

## Restrictions

Templates run in a sandbox, because entry fields can contain text from untrusted sources. Reading or changing files is blocked, as are names that start with an underscore. See the [upgrade actions for 3.23.0](UpgradeActions.md#3230-2026-12-27) for details.
