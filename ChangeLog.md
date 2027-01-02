---
title: ChangeLog
description: 
published: true
date: 2024-03-15T00:33:34.805Z
tags: 
editor: markdown
dateCreated: 2022-09-18T04:48:39.193Z
---

# Changelog
This changelog is in progress. It can be manually updated via the wiki, but is also updated automatically via select commit messages and new releases. The two comment lines with git hashes (`<!---a1234--->`) must not be changed or removed.

<!---a2b3396104f58554b815d3144c07db981ae337f8--->

## 3.25.3.dev (unreleased)

### Fixed

- thetvdb - Simplify name lookup fallback handling
- thetvdb - Address review feedback on name lookup fallback
- thetvdb - Fall back to TVMaze when name search returns 404

<!---c00751bf0895c47958b189ce4c694f7e1f4360f0--->

## 3.25.2 (2027-01-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.25.1...v3.25.2)

### Fixed

- templates - Drop the encoding regression test
- templates - Read template files as UTF-8 in the templates command
- parsing - Keep color range in guessit parser quality
- cli - Clarify --inject argument order
- cli - List --inject in `flexget execute --help`

### Added

- Anime mode for series (`identified_by: anime`)

## 3.25.1 (2026-12-31)

[all commits](https://github.com/Flexget/Flexget/compare/v3.25.0...v3.25.1)


## 3.25.0 (2026-12-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.24.0...v3.25.0)

### Fixed

- reject page and per_page below 1 in paginated API endpoints
- DelugeRPCClient version 2.2+ compatibility
- Bugs in the redacted, 1337x, hebits, alpharatio, limetorrents and torrentday plugins
- regexp_list - Fix crash in regexp-list list command
- seen - Correct help of seen forget command
- regexp_list - Fix crash when deleting a regexp that is not in the list
- series - allow season 0 specials before begin in tracking check
- series - keep season 0 parsed as ep so test_zeroes passes
- series - accept specials when begin is set
- pathscrub - scrub Windows reserved device names
- torrent_files - Decode directory names which are not UTF-8

### Changed

- myepisodes, myepisodes_list - Use the official API. `username` and `password` are replaced by `api_key`

### Removed

- Plugins for sites that no longer exist
- argenteam, awesomehd, cpasbien, ettv, horriblesubs, notwhatcd, torrentz - sites no longer exist

## 3.24.0 (2026-12-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.23.0...v3.24.0)



## 3.23.0 (2026-12-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.25...v3.23.0)



## 3.22.25 (2026-12-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.24...v3.22.25)


## 3.22.24 (2026-12-21)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.23...v3.22.24)


## 3.22.23 (2026-12-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.22...v3.22.23)


## 3.22.22 (2026-12-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.21...v3.22.22)


## 3.22.21 (2026-12-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.20...v3.22.21)


## 3.22.20 (2026-12-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.19...v3.22.20)


## 3.22.19 (2026-12-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.18...v3.22.19)


## 3.22.18 (2026-12-06)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.17...v3.22.18)

### Fixed

- series - Preserve final season in custom IDs

## 3.22.17 (2026-12-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.16...v3.22.17)


## 3.22.16 (2026-12-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.15...v3.22.16)


## 3.22.15 (2026-11-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.14...v3.22.15)


## 3.22.14 (2026-11-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.13...v3.22.14)


## 3.22.13 (2026-11-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.12...v3.22.13)


## 3.22.12 (2026-11-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.11...v3.22.12)

### Fixed

- torznab - Keep guid, link, comments and pubDate from feed items

## 3.22.11 (2026-11-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.10...v3.22.11)


## 3.22.10 (2026-11-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.9...v3.22.10)


## 3.22.9 (2026-10-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.8...v3.22.9)


## 3.22.8 (2026-10-26)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.7...v3.22.8)


## 3.22.7 (2026-10-25)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.6...v3.22.7)

### Fixed

- trakt_lookup - guard pagination against non-list responses and add courtesy rate limit
- trakt_lookup - Paginate trakt user data requests

## 3.22.6 (2026-10-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.5...v3.22.6)


## 3.22.5 (2026-10-17)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.4...v3.22.5)


## 3.22.4 (2026-10-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.3...v3.22.4)


## 3.22.3 (2026-10-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.2...v3.22.3)


## 3.22.2 (2026-10-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.1...v3.22.2)


## 3.22.1 (2026-10-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.22.0...v3.22.1)


## 3.22.0 (2026-10-07)

[all commits](https://github.com/Flexget/Flexget/compare/v3.21.4...v3.22.0)



## 3.21.4 (2026-10-05)

[all commits](https://github.com/Flexget/Flexget/compare/v3.21.3...v3.21.4)


## 3.21.3 (2026-09-28)

[all commits](https://github.com/Flexget/Flexget/compare/v3.21.2...v3.21.3)


## 3.21.2 (2026-09-21)

[all commits](https://github.com/Flexget/Flexget/compare/v3.21.1...v3.21.2)


## 3.21.1 (2026-09-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.21.0...v3.21.1)


## 3.21.0 (2026-09-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.14...v3.21.0)



## 3.20.14 (2026-09-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.13...v3.20.14)


## 3.20.13 (2026-09-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.12...v3.20.13)


## 3.20.12 (2026-09-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.11...v3.20.12)


## 3.20.11 (2026-09-07)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.10...v3.20.11)


## 3.20.10 (2026-08-31)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.9...v3.20.10)


## 3.20.9 (2026-08-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.8...v3.20.9)


## 3.20.8 (2026-08-26)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.7...v3.20.8)


## 3.20.7 (2026-08-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.6...v3.20.7)


## 3.20.6 (2026-08-18)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.5...v3.20.6)


## 3.20.5 (2026-08-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.4...v3.20.5)


## 3.20.4 (2026-08-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.3...v3.20.4)


## 3.20.3 (2026-08-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.2...v3.20.3)


## 3.20.2 (2026-08-07)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.1...v3.20.2)


## 3.20.1 (2026-08-05)

[all commits](https://github.com/Flexget/Flexget/compare/v3.20.0...v3.20.1)


## 3.20.0 (2026-08-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.32...v3.20.0)



## 3.19.32 (2026-08-03)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.31...v3.19.32)


## 3.19.31 (2026-07-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.30...v3.19.31)


## 3.19.30 (2026-07-20)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.29...v3.19.30)


## 3.19.29 (2026-07-18)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.28...v3.19.29)


## 3.19.28 (2026-07-13)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.27...v3.19.28)


## 3.19.27 (2026-07-06)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.26...v3.19.27)


## 3.19.26 (2026-06-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.25...v3.19.26)


## 3.19.25 (2026-06-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.24...v3.19.25)


## 3.19.24 (2026-06-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.23...v3.19.24)


## 3.19.23 (2026-06-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.22...v3.19.23)


## 3.19.22 (2026-05-25)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.21...v3.19.22)


## 3.19.21 (2026-05-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.20...v3.19.21)


## 3.19.20 (2026-05-18)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.19...v3.19.20)


## 3.19.19 (2026-05-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.18...v3.19.19)


## 3.19.18 (2026-05-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.17...v3.19.18)


## 3.19.17 (2026-05-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.16...v3.19.17)


## 3.19.16 (2026-05-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.15...v3.19.16)


## 3.19.15 (2026-04-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.14...v3.19.15)


## 3.19.14 (2026-04-21)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.13...v3.19.14)


## 3.19.13 (2026-04-20)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.12...v3.19.13)


## 3.19.12 (2026-04-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.11...v3.19.12)

### Fixed

- Update YTS search plugin

## 3.19.11 (2026-04-13)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.10...v3.19.11)


## 3.19.10 (2026-04-06)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.9...v3.19.10)


## 3.19.9 (2026-04-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.8...v3.19.9)


## 3.19.8 (2026-03-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.7...v3.19.8)


## 3.19.7 (2026-03-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.6...v3.19.7)


## 3.19.6 (2026-03-28)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.5...v3.19.6)


## 3.19.5 (2026-03-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.4...v3.19.5)


## 3.19.4 (2026-03-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.3...v3.19.4)


## 3.19.3 (2026-03-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.2...v3.19.3)


## 3.19.2 (2026-03-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.1...v3.19.2)


## 3.19.1 (2026-03-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.19.0...v3.19.1)


## 3.19.0 (2026-03-05)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.54...v3.19.0)

### Deprecated

- Deprecate the '--autoreload-config' argument

## 3.18.54 (2026-03-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.53...v3.18.54)


## 3.18.53 (2026-03-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.52...v3.18.53)


## 3.18.52 (2026-02-25)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.51...v3.18.52)


## 3.18.51 (2026-02-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.50...v3.18.51)


## 3.18.50 (2026-02-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.49...v3.18.50)


## 3.18.49 (2026-02-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.48...v3.18.49)


## 3.18.48 (2026-02-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.47...v3.18.48)


## 3.18.47 (2026-02-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.46...v3.18.47)


## 3.18.46 (2026-02-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.45...v3.18.46)


## 3.18.45 (2026-02-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.44...v3.18.45)


## 3.18.44 (2026-02-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.43...v3.18.44)


## 3.18.43 (2026-02-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.42...v3.18.43)


## 3.18.42 (2026-01-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.41...v3.18.42)


## 3.18.41 (2026-01-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.40...v3.18.41)


## 3.18.40 (2026-01-26)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.39...v3.18.40)


## 3.18.39 (2026-01-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.38...v3.18.39)


## 3.18.38 (2026-01-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.37...v3.18.38)

### Fixed

- Trakt Lookup

## 3.18.37 (2026-01-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.36...v3.18.37)


## 3.18.36 (2026-01-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.35...v3.18.36)


## 3.18.35 (2026-01-05)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.34...v3.18.35)


## 3.18.34 (2025-12-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.33...v3.18.34)


## 3.18.33 (2025-12-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.32...v3.18.33)


## 3.18.32 (2025-12-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.31...v3.18.32)


## 3.18.31 (2025-12-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.30...v3.18.31)


## 3.18.30 (2025-12-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.29...v3.18.30)


## 3.18.29 (2025-12-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.28...v3.18.29)


## 3.18.28 (2025-12-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.27...v3.18.28)


## 3.18.27 (2025-11-25)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.26...v3.18.27)


## 3.18.26 (2025-11-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.25...v3.18.26)


## 3.18.25 (2025-11-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.24...v3.18.25)


## 3.18.24 (2025-11-17)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.23...v3.18.24)


## 3.18.23 (2025-11-13)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.22...v3.18.23)


## 3.18.22 (2025-11-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.20...v3.18.22)

### Added

- qBittorrent: add option for incomplete save path

## 3.18.20 (2025-10-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.19...v3.18.20)


## 3.18.19 (2025-10-26)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.18...v3.18.19)


## 3.18.18 (2025-10-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.17...v3.18.18)


## 3.18.17 (2025-10-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.16...v3.18.17)


## 3.18.16 (2025-10-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.15...v3.18.16)


## 3.18.15 (2025-10-13)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.14...v3.18.15)


## 3.18.14 (2025-10-06)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.13...v3.18.14)

### Fixed

- `tmdb_lookup` crashes due to new undocumented field from the API

## 3.18.13 (2025-10-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.12...v3.18.13)


## 3.18.12 (2025-09-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.11...v3.18.12)


## 3.18.11 (2025-09-26)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.10...v3.18.11)


## 3.18.10 (2025-09-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.9...v3.18.10)


## 3.18.9 (2025-09-18)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.8...v3.18.9)


## 3.18.8 (2025-09-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.7...v3.18.8)


## 3.18.7 (2025-09-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.6...v3.18.7)


## 3.18.6 (2025-09-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.5...v3.18.6)


## 3.18.5 (2025-09-05)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.4...v3.18.5)


## 3.18.4 (2025-09-03)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.3...v3.18.4)


## 3.18.3 (2025-09-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.2...v3.18.3)


## 3.18.2 (2025-09-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.1...v3.18.2)


## 3.18.1 (2025-08-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.18.0...v3.18.1)

### Added

- Update Slack notifier to handle two separate versions, Legacy and Block Kit
- Update Slack notifier to handle two separate versions

## 3.18.0 (2025-08-27)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.17...v3.18.0)



## 3.17.17 (2025-08-25)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.16...v3.17.17)


## 3.17.16 (2025-08-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.15...v3.17.16)


## 3.17.15 (2025-08-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.14...v3.17.15)


## 3.17.14 (2025-08-22)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.13...v3.17.14)


## 3.17.13 (2025-08-19)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.12...v3.17.13)


## 3.17.12 (2025-08-18)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.11...v3.17.12)


## 3.17.11 (2025-08-15)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.10...v3.17.11)


## 3.17.10 (2025-08-13)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.9...v3.17.10)


## 3.17.9 (2025-08-12)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.8...v3.17.9)


## 3.17.8 (2025-08-11)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.7...v3.17.8)


## 3.17.7 (2025-08-09)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.6...v3.17.7)


## 3.17.6 (2025-08-08)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.5...v3.17.6)


## 3.17.5 (2025-08-07)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.4...v3.17.5)


## 3.17.4 (2025-08-04)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.3...v3.17.4)


## 3.17.3 (2025-08-02)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.2...v3.17.3)

### Changed

- Renamed colorspace quality `hybrid-hdr` to `hybrid_hdr`

## 3.17.2 (2025-08-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.1...v3.17.2)


## 3.17.1 (2025-07-28)

[all commits](https://github.com/Flexget/Flexget/compare/v3.17.0...v3.17.1)


## 3.17.0 (2025-07-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.15...v3.17.0)



## 3.16.15 (2025-07-21)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.14...v3.16.15)


## 3.16.14 (2025-07-14)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.13...v3.16.14)


## 3.16.13 (2025-07-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.12...v3.16.13)

### Changed

- AniList: Map more relations and make their lookup lazy

## 3.16.12 (2025-07-01)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.11...v3.16.12)


## 3.16.11 (2025-06-30)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.10...v3.16.11)


## 3.16.10 (2025-06-29)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.9...v3.16.10)


## 3.16.9 (2025-06-24)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.8...v3.16.9)


## 3.16.8 (2025-06-23)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.7...v3.16.8)


## 3.16.7 (2025-06-21)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.6...v3.16.7)

### Added

- `hybrid-hdr` Quality for Color Range

## 3.16.6 (2025-06-16)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.5...v3.16.6)


## 3.16.5 (2025-06-10)

[all commits](https://github.com/Flexget/Flexget/compare/v3.16.4...v3.16.5)

## 3.16.4 (2025-06-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.16.3...v3.16.4)

## 3.16.3 (2025-05-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.16.2...v3.16.3)

## 3.16.2 (2025-05-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.16.1...v3.16.2)

## 3.16.1 (2025-05-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.16.0...v3.16.1)

## 3.16.0 (2025-05-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.42...v3.16.0)
### Fixed
- Fix jinja filters regarding path
- Fix jinja filters regarding path


## 3.15.42 (2025-05-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.41...v3.15.42)

## 3.15.41 (2025-05-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.40...v3.15.41)

## 3.15.40 (2025-05-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.39...v3.15.40)

## 3.15.39 (2025-05-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.38...v3.15.39)

## 3.15.38 (2025-05-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.37...v3.15.38)

## 3.15.37 (2025-04-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.34...v3.15.37)
### Fixed
- Fix the `nzb_size` plugin


## 3.15.34 (2025-04-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.33...v3.15.34)

## 3.15.33 (2025-04-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.32...v3.15.33)

## 3.15.32 (2025-04-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.31...v3.15.32)
### Added
- Add encoding option for the `ftp_list` plugin
- Add an encoding option for the `ftp_list` plugin


## 3.15.31 (2025-03-31)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.30...v3.15.31)

## 3.15.30 (2025-03-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.29...v3.15.30)

## 3.15.29 (2025-03-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.28...v3.15.29)

## 3.15.28 (2025-03-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.27...v3.15.28)

## 3.15.27 (2025-03-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.26...v3.15.27)

## 3.15.26 (2025-03-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.25...v3.15.26)

## 3.15.25 (2025-03-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.24...v3.15.25)

## 3.15.24 (2025-03-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.23...v3.15.24)

## 3.15.23 (2025-03-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.22...v3.15.23)

## 3.15.22 (2025-03-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.21...v3.15.22)

## 3.15.21 (2025-03-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.20...v3.15.21)

## 3.15.20 (2025-03-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.19...v3.15.20)

## 3.15.19 (2025-03-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.18...v3.15.19)

## 3.15.18 (2025-03-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.17...v3.15.18)
### Changed
- transmission: now preserves the order labels are added


## 3.15.17 (2025-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.16...v3.15.17)

## 3.15.16 (2025-02-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.15...v3.15.16)

## 3.15.15 (2025-02-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.14...v3.15.15)

## 3.15.14 (2025-02-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.13...v3.15.14)

## 3.15.13 (2025-02-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.12...v3.15.13)
### Changed
- populate more entry fields from imdb_watchlist
- Add strip_dates option to imdb_watchlist


## 3.15.12 (2025-02-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.11...v3.15.12)
### Fixed
- series: Strip all instances of quality from the title before attempting parsing to reduce bad matches of qualities as episode ids.

### Changed
- next_series_episodes: Put a limit on number of episodes to backfill [#4244](https://github.com/Flexget/Flexget/issues/4244)
- next_series_episodes: Don't do backfill if there are more than 50 missing episodes. refs [#4237](https://github.com/Flexget/Flexget/issues/4237)


## 3.15.11 (2025-02-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.10...v3.15.11)
### Removed
- Remove unused or redundant dependencies
- Remove unused dependencies

### Added
- Add support for testing extras
- Add support for testing extras

### Fixed
- Python run-time won't complain about `-> (int, int)`, but it is not correct type annotation according to PEP 484. https://stackoverflow.com/a/43443331/12340650


## 3.15.10 (2025-02-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.9...v3.15.10)

## 3.15.9 (2025-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.8...v3.15.9)

## 3.15.8 (2025-02-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.7...v3.15.8)

## 3.15.7 (2025-02-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.6...v3.15.7)

## 3.15.6 (2025-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.5...v3.15.6)

## 3.15.5 (2025-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.4...v3.15.5)
### Fixed
- These are actually class methods
- These are actually class methods


## 3.15.4 (2025-02-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.3...v3.15.4)
### Fixed
- Fix imdb_watchlist to work with changes at imdb


## 3.15.3 (2025-02-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.2...v3.15.3)
### Changed
- Allow `exists_movie` to recurse subfolders


## 3.15.2 (2025-02-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.1...v3.15.2)

## 3.15.1 (2025-02-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.15.0...v3.15.1)

## 3.15.0 (2025-02-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.14.4...v3.15.0)
### Removed
- Remove the `cfscraper` plugin


## 3.14.4 (2025-02-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.14.3...v3.14.4)

## 3.14.3 (2025-02-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.14.2...v3.14.3)

## 3.14.2 (2025-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.14.1...v3.14.2)
### Changed
- Allow custom flexget jinja filters in variables plugin templates


## 3.14.1 (2025-02-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.14.0...v3.14.1)
### Changed
- Update JSON schemas to draft 2020-12


## 3.14.0 (2025-02-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.27...v3.14.0)
### Changed
- log the target when waiting for series timeframe
- Error out if series timeframe is set without a target. refs [#4201](https://github.com/Flexget/Flexget/issues/4201)


## 3.13.27 (2025-02-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.26...v3.13.27)

## 3.13.26 (2025-01-31)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.25...v3.13.26)

## 3.13.25 (2025-01-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.24...v3.13.25)

## 3.13.24 (2025-01-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.23...v3.13.24)

## 3.13.23 (2025-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.22...v3.13.23)

## 3.13.22 (2025-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.21...v3.13.22)

## 3.13.21 (2025-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.20...v3.13.21)
### Added
- Add export-schema cli command to output the full config json schema.


## 3.13.20 (2025-01-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.19...v3.13.20)

## 3.13.19 (2025-01-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.18...v3.13.19)
### Fixed
- Make sure cached_input doesn't crash if an input plugin returns None. fix [#4167](https://github.com/Flexget/Flexget/issues/4167)
- Make sure imdb_watchlist always input always returns a list. fix [#4167](https://github.com/Flexget/Flexget/issues/4167)

### Removed
- Remove `.editorconfig` ([#4183](https://github.com/Flexget/Flexget/issues/4183))


## 3.13.18 (2025-01-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.17...v3.13.18)

## 3.13.17 (2025-01-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.16...v3.13.17)

## 3.13.16 (2025-01-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.15...v3.13.16)

## 3.13.15 (2025-01-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.14...v3.13.15)

## 3.13.14 (2025-01-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.13...v3.13.14)

## 3.13.13 (2025-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.12...v3.13.13)

## 3.13.12 (2025-01-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.11...v3.13.12)
### Fixed
- Include optional deps in docker image again. fix [#4147](https://github.com/Flexget/Flexget/issues/4147)


## 3.13.11 (2025-01-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.10...v3.13.11)

## 3.13.10 (2025-01-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.9...v3.13.10)

## 3.13.9 (2025-01-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.8...v3.13.9)
### Fixed
- include the webui in releases again. fix [#4129](https://github.com/Flexget/Flexget/issues/4129)

### Removed
- Deprecate `cloudscraper` it has been broken anyway


## 3.13.8 (2025-01-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.7...v3.13.8)
### Added
- New extras to install optional dependencies needed for plugins along with flexget: deluge, qbittorrent, telegram, transmission


##  (2025-01-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.6...v)
### Changed
- No longer pin dependencies to exact versions. Just restrict to major version.
- Change dependency manager to uv


## 3.13.6 (2025-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.5...v3.13.6)
### Changed
- Strictly ignore 19xx-20xx from episode parsing
- Strictly ignore 19xx-20xx from episode parsing


## 3.13.5 (2024-12-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.4...v3.13.5)

## 3.13.4 (2024-12-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.3...v3.13.4)
### Fixed
- Properly pin alpine version in docker image to fix segfault with pendulum. [#4085](https://github.com/Flexget/Flexget/issues/4085)


## 3.13.3 (2024-12-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.2...v3.13.3)
### Fixed
- Pin alpine version in docker image to fix segfault with pendulum. [#4085](https://github.com/Flexget/Flexget/issues/4085)


## 3.13.2 (2024-12-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.1...v3.13.2)
### Changed
- Accept Input Plugins in `content_filter`


## 3.13.1 (2024-12-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.13.0...v3.13.1)
### Fixed
- Stop requiring telegram module when telegram plugin is not in use.


## 3.13.0 (2024-12-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.12.4...v3.13.0)
### Changed
- telegram: Update python-telegram-bot from v12.8 to v21.9


## 3.12.4 (2024-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.12.3...v3.12.4)

## 3.12.3 (2024-12-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.12.2...v3.12.3)

## 3.12.2 (2024-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.12.1...v3.12.2)

## 3.12.1 (2024-12-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.12.0...v3.12.1)

## 3.12.0 (2024-12-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.58...v3.12.0)

## 3.11.58 (2024-11-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.57...v3.11.58)

## 3.11.57 (2024-11-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.56...v3.11.57)
### Fixed
- Make sure CoercingDateTimes don't crash when compared against unlike types. fix [#4024](https://github.com/Flexget/Flexget/issues/4024)


## 3.11.56 (2024-11-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.55...v3.11.56)
### Fixed
- Prevent error from redirect_url plugin when a redirect points to a magnet. fix [#3944](https://github.com/Flexget/Flexget/issues/3944)


## 3.11.55 (2024-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.54...v3.11.55)
### Changed
- free_space: Allow home dir (~) in path. fix [#4002](https://github.com/Flexget/Flexget/issues/4002)
- free_space: Allow specifying space with a unit, e.g. '10 GiB'


## 3.11.54 (2024-11-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.53...v3.11.54)

## 3.11.53 (2024-11-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.52...v3.11.53)

## 3.11.52 (2024-11-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.51...v3.11.52)
### Added
- qBittorrent: add options for ratio limit and seeding time limit


## 3.11.51 (2024-10-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.50...v3.11.51)
### Removed
- Remove --bugreport cli option


## 3.11.50 (2024-10-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.49...v3.11.50)

## 3.11.49 (2024-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.48...v3.11.49)

## 3.11.48 (2024-10-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.47...v3.11.48)
### Changed
- qbittorrent: make sure add_paused option works on qbittorrent 5


## 3.11.47 (2024-10-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.46...v3.11.47)

## 3.11.46 (2024-09-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.45...v3.11.46)

## 3.11.45 (2024-09-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.44...v3.11.45)
### Changed
- Update all pinned deps


## 3.11.44 (2024-09-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.43...v3.11.44)
### Changed
- Add simpler string-only format to mock plugin's schema


## 3.11.43 (2024-08-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.42...v3.11.43)
### Changed
- Stale lock files will be removed on startup if the old instance is not connectable.


## 3.11.42 (2024-08-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.41...v3.11.42)
### Fixed
- Telegram: Fix behavior change from [#4016](https://github.com/Flexget/Flexget/issues/4016)


## 3.11.41 (2024-07-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.40...v3.11.41)
### Added
- Discord Notifier: silent notification property


## 3.11.40 (2024-07-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.39...v3.11.40)

## 3.11.39 (2024-06-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.38...v3.11.39)
### Fixed
- : Wrap telegram imports to avoid runtime crashes
- : Wrap telegram imports to avoid runtime crashes


## 3.11.38 (2024-06-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.37...v3.11.38)
### Fixed
- Restrict python-telegram-bot version
- Import error preventing telegram notifier to initialize correctly


## 3.11.37 (2024-06-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.36...v3.11.37)

## 3.11.36 (2024-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.35...v3.11.36)
### Fixed
- Don't obscure errors with messages about tzinfo when doing invalid datetime comparisons
- from_transmission: transmission_date_done was not being set in the proper time zone


## 3.11.35 (2024-05-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.34...v3.11.35)

## 3.11.34 (2024-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.33...v3.11.34)
### Changed
- nfo_lookup: Fallback to movie.nfo if same name .nfo not found ([#3994](https://github.com/Flexget/Flexget/issues/3994))


## 3.11.33 (2024-05-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.32...v3.11.33)

## 3.11.32 (2024-05-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.31...v3.11.32)

## 3.11.31 (2024-05-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.30...v3.11.31)

## 3.11.30 (2024-04-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.29...v3.11.30)

## 3.11.29 (2024-04-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.28...v3.11.29)

## 3.11.28 (2024-04-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.27...v3.11.28)
### Changed
- *  best_quality: can now return multiple best entries
- Update best_quality.py ([#3959](https://github.com/Flexget/Flexget/issues/3959))


## 3.11.27 (2024-03-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.26...v3.11.27)

## 3.11.26 (2024-03-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.25...v3.11.26)

## 3.11.25 (2024-03-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.24...v3.11.25)

## 3.11.24 (2024-03-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.23...v3.11.24)

## 3.11.23 (2024-03-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.22...v3.11.23)

## 3.11.22 (2024-03-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.21...v3.11.22)

## 3.11.21 (2024-03-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.20...v3.11.21)

## 3.11.20 (2024-03-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.19...v3.11.20)
### Changed
- [EZTV](/Plugins/eztv): Support usage as a search and input plugin ([#3943](https://github.com/Flexget/Flexget/issues/3943))

### Removed
- RARBG - closed their portal


## 3.11.19 (2024-02-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.18...v3.11.19)

## 3.11.18 (2024-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.17...v3.11.18)

## 3.11.17 (2024-02-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.16...v3.11.17)
### Fixed
- convert_magnet: Fix compatibility with newer libtorrent versions.


## 3.11.16 (2024-02-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.15...v3.11.16)
### Changed
- sonarr: update API version to v3 ([#3914](https://github.com/Flexget/Flexget/issues/3914))


## 3.11.15 (2024-02-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.14...v3.11.15)

## 3.11.14 (2024-01-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.13...v3.11.14)

## 3.11.13 (2024-01-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.12...v3.11.13)

## 3.11.12 (2024-01-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.11...v3.11.12)
### Changed
- transmission: update version of transmission-rpc library


## 3.11.11 (2024-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.10...v3.11.11)

## 3.11.10 (2024-01-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.9...v3.11.10)

## 3.11.9 (2024-01-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.8...v3.11.9)

## 3.11.8 (2024-01-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.7...v3.11.8)
### Fixed
- quality system: Identify AVC as h264 ([#3918](https://github.com/Flexget/Flexget/issues/3918))


## 3.11.7 (2024-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.6...v3.11.7)

## 3.11.6 (2024-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.5...v3.11.6)
### Fixed
- DeprecationWarning from jsonschema module


## 3.11.5 (2024-01-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.4...v3.11.5)
### Fixed
- Make sure dates parsed using `parsedate` jinja filter can be compared with or without timezone. refs [#3912](https://github.com/Flexget/Flexget/issues/3912)


## 3.11.4 (2024-01-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.3...v3.11.4)
### Changed
- Bump dependencies


## 3.11.3 (2023-12-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.2...v3.11.3)
### Changed
- Improves string output when subtracting dates in templates, or using .diff()

### Fixed
- discord notifier: Unhandled crash on timeout. [#3909](https://github.com/Flexget/Flexget/issues/3909)


## 3.11.2 (2023-12-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.1...v3.11.2)
### Changed
- Allow comparing 'date's to 'datetime's in templates rather than failing. The date will be considered to be at midnight in the same timezone as the datetime.
- Revert the casting of 'date's to 'datetime's when set as entry fields ([#3907](https://github.com/Flexget/Flexget/issues/3907))

### Fixed
- These changes fix some templates/if statements that weren't backwards compatible as intended in 3.11.0


## 3.11.1 (2023-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.11.0...v3.11.1)

## 3.11.0 (2023-12-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.7...v3.11.0)
### Changed
- add 'NVENC' and 'AV-1' as codecs in the quality system

### Added
- ombi_list plugin


## 3.10.7 (2023-12-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.6...v3.10.7)
### Fixed
- alpharatio: strips characters from search that alpharatio doesn't handle


## 3.10.6 (2023-12-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.5...v3.10.6)

## 3.10.5 (2023-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.4...v3.10.5)
### Changed
- dependency updates ([#3895](https://github.com/Flexget/Flexget/issues/3895))


## 3.10.4 (2023-12-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.3...v3.10.4)

## 3.10.3 (2023-12-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.2...v3.10.3)
### Added
- transmission: allow Jinja templating for labels ([#3886](https://github.com/Flexget/Flexget/issues/3886))
- Python 3.12 support


## 3.10.2 (2023-11-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.1...v3.10.2)

## 3.10.1 (2023-11-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.10.0...v3.10.1)

## 3.10.0 (2023-11-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.19...v3.10.0)
### Fixed
- passthepopcorn: Fixes login and rate limit issues.
- copy: prevent failing when copying between certain file systems

### Changed
- Drop support for python 3.7
- passthepopcorn: Improves searching and matching.
- passthepopcorn: Switch to using apiuser and apikey instead of username and password.


## 3.9.19 (2023-11-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.18...v3.9.19)

## 3.9.18 (2023-11-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.17...v3.9.18)
### Fixed
- ncore: fix parsing of several fields


## 3.9.17 (2023-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.16...v3.9.17)

## 3.9.16 (2023-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.15...v3.9.16)

## 3.9.15 (2023-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.14...v3.9.15)

## 3.9.14 (2023-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.13...v3.9.14)

## 3.9.13 (2023-10-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.12...v3.9.13)

## 3.9.12 (2023-10-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.11...v3.9.12)

## 3.9.11 (2023-10-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.10...v3.9.11)

## 3.9.10 (2023-09-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.9...v3.9.10)

## 3.9.9 (2023-09-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.8...v3.9.9)

## 3.9.8 (2023-09-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.7...v3.9.8)

## 3.9.7 (2023-09-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.6...v3.9.7)

## 3.9.6 (2023-08-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.5...v3.9.6)

## 3.9.5 (2023-08-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.4...v3.9.5)

## 3.9.4 (2023-08-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.3...v3.9.4)

## 3.9.3 (2023-08-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.2...v3.9.3)
### Changed
- Discord embed colors now support Jinja


## 3.9.2 (2023-08-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9.1...v3.9.2)
### Added
- webui version 2.0.29


## 3.9.1 (2023-08-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.9...v3.9.1)

## 3.9 (2023-08-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.7...v3.9)
### Changed
- *  Remove tracking from series plugin
- Remove tracking from series plugin ([#3679](https://github.com/Flexget/Flexget/issues/3679))
- seen CLI: Improved --task parameter behavior

### Added
- *  imdb_watchlist ratings includes imdb_user_score field


## 3.8.7 (2023-08-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.6...v3.8.7)

## 3.8.6 (2023-08-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.5...v3.8.6)
### Fixed
- dump: Make sure dump can't crash printing `None` values.


## 3.8.5 (2023-08-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.4...v3.8.5)
### Changed
- allow manually specifying a unit for the format_filesize helper (and format_size jinja filter)


## 3.8.4 (2023-08-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.3...v3.8.4)
### Added
- Add format_size jinja filter to format a number of bytes into a human readable format


## 3.8.3 (2023-08-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.2...v3.8.3)

## 3.8.2 (2023-08-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.1...v3.8.2)
### Fixed
- content_size: Make sure max size is unlimited when unspecified.

### Changed
- rtorrent: now supports the purge action to remove torrent and delete files ([#3811](https://github.com/Flexget/Flexget/issues/3811))


## 3.8.1 (2023-08-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.8.0...v3.8.1)
### Changed
- rtorrent: add the ability to read and set custom fields ([#3807](https://github.com/Flexget/Flexget/issues/3807))


## 3.8.0 (2023-07-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.11...v3.8.0)
### Changed
- --dump: Print human-readable content_size along with raw bytes
- Standardize content_size field to be in bytes


## 3.7.11 (2023-07-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.10...v3.7.11)

## 3.7.10 (2023-07-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.9...v3.7.10)

## 3.7.9 (2023-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.8...v3.7.9)

## 3.7.8 (2023-06-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.7...v3.7.8)

## 3.7.7 (2023-06-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.5...v3.7.7)
### Fixed
- newznab: requests after first request skipped parameters ([#3795](https://github.com/Flexget/Flexget/issues/3795))
- transmission: fix content_filename for magnets


## 3.7.5 (2023-06-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.4...v3.7.5)
### Fixed
- pyload: Fix pyload-ng api support
- pyload: Fix pyload-ng api support


## 3.7.4 (2023-06-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.3...v3.7.4)
### Fixed
- pending_list: Fix crash when outputting table to terminal


## 3.7.3 (2023-05-31)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.2...v3.7.3)

## 3.7.2 (2023-05-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.1...v3.7.2)
### Fixed
- transmission: Fix transmission deprecation warnings


## 3.7.1 (2023-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.7.0...v3.7.1)
### Fixed
- *  download: Fix streaming downloads to disk instead of loading entirely in memory. fix [#3762](https://github.com/Flexget/Flexget/issues/3762) ([#3764](https://github.com/Flexget/Flexget/issues/3764))
- *  from_transmission: Don't crash when generating done_date. fix [#3745](https://github.com/Flexget/Flexget/issues/3745)
- *  transmission: transmission-rpc deprecated base64 torrent content ([#3715](https://github.com/Flexget/Flexget/issues/3715))
- *  Memory leak when there is no sys.stderr ([#3701](https://github.com/Flexget/Flexget/issues/3701))
- *  memusage plugin crashes with windows
- *  memusage debugging module updated for python 3
- *  sftp_list host_key accessing exception ([#3694](https://github.com/Flexget/Flexget/issues/3694))
- *  pyload ng ([#3684](https://github.com/Flexget/Flexget/issues/3684))
- irc: Update irc to download tracker config correctly
- *  imdb_lookup: updated the scraper for the newish html structure
- emby: solve reconnect error ([#3772](https://github.com/Flexget/Flexget/issues/3772))

### Added
- *  template filter to parse human-readable file size to bytes ([#3750](https://github.com/Flexget/Flexget/issues/3750))
- *  sftp plugin supports additional SSH key types ([#3714](https://github.com/Flexget/Flexget/issues/3714))
- *  Torznab: Add timeout parameter ([#2738](https://github.com/Flexget/Flexget/issues/2738))
- *  from_qbittorrent plugin ([#3692](https://github.com/Flexget/Flexget/issues/3692))

### Changed
- *  morethantv: Update categories to match website
- *  Update dockerfile for faster builds and smaller updates
- *  rarbg: allow using domain_delay and increase default delay. fix [#3705](https://github.com/Flexget/Flexget/issues/3705)
- pushsafer: Adds more options to customize notification
- *  Add support for 'labels' in Transmission. ([#3693](https://github.com/Flexget/Flexget/issues/3693))


## 3.7.0 (2023-05-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.9...v3.7.0)
### Changed
- morethantv: Update categories to match website


## 3.6.9 (2023-05-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.8...v3.6.9)
### Fixed
- download: Fix streaming downloads to disk instead of loading entirely in memory. fix [#3762](https://github.com/Flexget/Flexget/issues/3762) ([#3764](https://github.com/Flexget/Flexget/issues/3764))


## 3.6.8 (2023-05-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.7...v3.6.8)
### Changed
- Update dockerfile for faster builds and smaller updates


## 3.6.7 (2023-05-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.6...v3.6.7)
### Added
- template filter to parse human-readable file size to bytes ([#3750](https://github.com/Flexget/Flexget/issues/3750))


## 3.6.6 (2023-05-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.5...v3.6.6)

## 3.6.5 (2023-05-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.4...v3.6.5)
### Fixed
- from_transmission: Don't crash when generating done_date. fix [#3745](https://github.com/Flexget/Flexget/issues/3745)


## 3.6.4 (2023-04-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.3...v3.6.4)

## 3.6.3 (2023-04-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.2...v3.6.3)

## 3.6.2 (2023-04-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.1...v3.6.2)
### Changed
- docker: Move to Python 3.11

## 3.6.1 (2023-04-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.6.0...v3.6.1)
### Changed
- rarbg: allow using domain_delay and increase default delay. fix [#3705](https://github.com/Flexget/Flexget/issues/3705)


## 3.6.0 (2023-04-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.36...v3.6.0)

## 3.5.36 (2023-04-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.35...v3.5.36)

## 3.5.35 (2023-04-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.34...v3.5.35)

## 3.5.34 (2023-03-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.33...v3.5.34)

## 3.5.33 (2023-03-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.32...v3.5.33)
### Changed
- pushsafer: Adds more options to customize notification


## 3.5.32 (2023-03-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.31...v3.5.32)
### Added
- sftp plugin supports additional SSH key types ([#3714](https://github.com/Flexget/Flexget/issues/3714))


## 3.5.31 (2023-03-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.30...v3.5.31)
### Fixed
- transmission: transmission-rpc deprecated base64 torrent content ([#3715](https://github.com/Flexget/Flexget/issues/3715))

### Added
- Torznab: Add timeout parameter ([#2738](https://github.com/Flexget/Flexget/issues/2738))


## 3.5.30 (2023-03-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.29...v3.5.30)

## 3.5.29 (2023-03-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.28...v3.5.29)
### Fixed
- Memory leak when there is no sys.stderr ([#3701](https://github.com/Flexget/Flexget/issues/3701))


## 3.5.28 (2023-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.27...v3.5.28)
### Fixed
- memusage plugin crashes with windows
- memusage debugging module updated for python 3


## 3.5.27 (2023-02-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.26...v3.5.27)
### Added
- from_qbittorrent plugin ([#3692](https://github.com/Flexget/Flexget/issues/3692))

### Changed
- Add support for 'labels' in Transmission. ([#3693](https://github.com/Flexget/Flexget/issues/3693))


## 3.5.26 (2023-02-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.25...v3.5.26)
### Fixed
- sftp_list host_key accessing exception ([#3694](https://github.com/Flexget/Flexget/issues/3694))


## 3.5.25 (2023-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.24...v3.5.25)

## 3.5.24 (2023-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.23...v3.5.24)
### Fixed
- pyload ng ([#3684](https://github.com/Flexget/Flexget/issues/3684))


## 3.5.23 (2023-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.22...v3.5.23)

## 3.5.22 (2023-02-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.21...v3.5.22)
### Fixed
- irc: Update irc to download tracker config correctly


## 3.5.21 (2023-01-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.20...v3.5.21)

## 3.5.20 (2023-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.19...v3.5.20)

## 3.5.19 (2023-01-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.18...v3.5.19)

## 3.5.18 (2023-01-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.17...v3.5.18)
### Fixed
- Version checker url in crash report log message ([#3656](https://github.com/Flexget/Flexget/issues/3656))


## 3.5.17 (2023-01-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.16...v3.5.17)
### Fixed
- magnetdl import error ([#3651](https://github.com/Flexget/Flexget/issues/3651))


## 3.5.16 (2023-01-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.15...v3.5.16)

## 3.5.15 (2022-12-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.14...v3.5.15)
### Fixed
- magnetdl error 404 when search string contains a special character ([#3644](https://github.com/Flexget/Flexget/issues/3644))


## 3.5.14 (2022-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.13...v3.5.14)

## 3.5.13 (2022-12-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.12...v3.5.13)

## 3.5.12 (2022-12-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.11...v3.5.12)

## 3.5.11 (2022-12-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.10...v3.5.11)
### Fixed
- iptorrents: Add a delay between requests to avoid being rate limited


## 3.5.10 (2022-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.9...v3.5.10)
### Added
- plex_watchlist: Add a new list plugin to access plex watchlist  ([#3632](https://github.com/Flexget/Flexget/issues/3632))


## 3.5.9 (2022-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.8...v3.5.9)
### Fixed
- Make sure http connections get closed automatically. o_O


## 3.5.8 (2022-12-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.7...v3.5.8)
### Fixed
- toast icon path ([#3628](https://github.com/Flexget/Flexget/issues/3628))
- handling of empty `url` in *toast* on macOS ([#3629](https://github.com/Flexget/Flexget/issues/3629))
- imdb_lookup: avoid 403 by spoofing browser user agent

### Added
- matrix notifier ([#3529](https://github.com/Flexget/Flexget/issues/3529))


## 3.5.7 (2022-12-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.6...v3.5.7)

## 3.5.6 (2022-11-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.5...v3.5.6)

## 3.5.5 (2022-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.4...v3.5.5)
### Fixed
- Fix crash with --dump with certain bracketed URLs.
- Fix crash with --dump with certain bracketed text.


## 3.5.4 (2022-11-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.3...v3.5.4)
### Changed
- from_transmission: Add activityDate and isStalled fields


## 3.5.3 (2022-11-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.2...v3.5.3)
### Fixed
- Fix hanging when sending commands to the daemon. [#3601](https://github.com/Flexget/Flexget/issues/3601)


## 3.5.2 (2022-11-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.1...v3.5.2)

## 3.5.1 (2022-11-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.5.0...v3.5.1)
### Fixed
- Fixed wheel release properly specifying dependencies

## 3.5.0 (2022-11-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.4.2...v3.5.0)
### Removed
- Python 3.6 support has been dropped
### Changed
- (development) Poetry is now used for dependency management
- Many dependencies have been updated

### Added
- Python 3.11 support


## 3.4.2 (2022-10-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.4.1...v3.4.2)
### Fixed
- imdb_lookup: fix populating plot_keywords
- imdb_lookup: fix populating plot_outline
- imdb_lookup: fix searching by using the suggestions api


## 3.4.1 (2022-10-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.4.0...v3.4.1)
### Changed
- docker: Push to docker hub as well as ghcr


## 3.4.0 (2022-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.41...v3.4.0)
### Changed
- docker: make `/config` the default location to mount the config directory. See [UpgradeActions](/UpgradeActions#340-2022-10-25)


## 3.3.41 (2022-10-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.40...v3.3.41)

## 3.3.40 (2022-10-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.39...v3.3.40)
### Fixed
- docker: Fix webui build in docker release

### Changed
- newznab: Search using more IDs than just tvrage if available

### Added
- series pack support for guessit parser ([#3548](https://github.com/Flexget/Flexget/issues/3548))


## 3.3.39 (2022-10-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.38...v3.3.39)

## 3.3.38 (2022-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.37...v3.3.38)
### Fixed
- release: add changelog to release body with changelog-builder-action

### Changed
- Dockerfile: switch to python 3.10


## 3.3.37 (2022-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.36...v3.3.37)
### Fixed
- morethantv domain ([#3492](https://github.com/Flexget/Flexget/issues/3492))
- morethantv domain ([#3492](https://github.com/Flexget/Flexget/issues/3492))


## 3.3.36 (2022-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.35...v3.3.36)
### Fixed
- docker: typo on tags and labels


## 3.3.35 (2022-10-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.34...v3.3.35)
### Fixed
- docker: typo on develop caching, extra latest tag on releases tag

### Changed
- Add warning that python 3.6 will not be supported soon.


## 3.3.34 (2022-10-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.33...v3.3.34)
### Added
- docker: build caching
- docker: tzdata for timezone support via env


## 3.3.33 (2022-10-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.32...v3.3.33)
### Added
- Notification plugin for Bark


## 3.3.32 (2022-10-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.31...v3.3.32)

## 3.3.31 (2022-10-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.30...v3.3.31)
### Fixed
- aria2: Auto-covert aria options to strings (which is required by their api)
- kitsu: fix plugin failures, allow user_id login


## 3.3.30 (2022-09-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.29...v3.3.30)
### Fixed
- Aria2 works again via jsonrpc


## 3.3.29 (2022-09-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.28...v3.3.29)

## 3.3.28 (2022-09-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.27...v3.3.28)

## 3.3.27 (2022-09-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.26...v3.3.27)

## 3.3.26 (2022-09-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.25...v3.3.26)

## 3.3.25 (2022-09-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.24...v3.3.25)
### Added
- MQTT notify plugin ([#2624](https://github.com/Flexget/Flexget/issues/2624))


## 3.3.24 (2022-08-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.23...v3.3.24)

## 3.3.23 (2022-08-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.22...v3.3.23)
### Fixed
- trakt_list titles without translation


## 3.3.22 (2022-07-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.21...v3.3.22)
### Fixed
- ncore site category fix ([#3508](https://github.com/Flexget/Flexget/issues/3508))

### Changed
- html should stop on 404 by default
- html plugin add stop_when_404 increment option ([#3240](https://github.com/Flexget/Flexget/issues/3240))


## 3.3.21 (2022-07-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.20...v3.3.21)
### Fixed
- add colorama back in requirements


## 3.3.20 (2022-07-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.19...v3.3.20)
### Fixed
- skip all test_decompress tests if rarfile module missing
- Telegram notify - fix distutils deprecation warning
- replace use of distutils with pacakge to remove deprecation warning
- medusa - use correct header for bearer token
- medusa - use correct header for bearer token


## 3.3.19 (2022-07-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.18...v3.3.19)
### Added
- webui version 2.0.28
- ncore site ([#3468](https://github.com/Flexget/Flexget/issues/3468))


## 3.3.18 (2022-06-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.17...v3.3.18)

## 3.3.17 (2022-06-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.16...v3.3.17)
### Fixed
- parsing improvements for quality hdrplus


## 3.3.16 (2022-06-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.15...v3.3.16)
### Fixed
- convert_magnet - correct issues with certain url characters ([#3477](https://github.com/Flexget/Flexget/issues/3477))


## 3.3.15 (2022-06-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.14...v3.3.15)
### Fixed
- use datetime to detect running systems tzinfo
- use datetime to detect running systems tzinfo


## 3.3.14 (2022-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.13...v3.3.14)
### Changed
- Added pagination to `my_anime_list`
- Added pagination to `my_anime_list`


## 3.3.13 (2022-05-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.12...v3.3.13)
### Added
- ntfy.sh notification support
- add ntfy.sh notifier support


## 3.3.12 (2022-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.11...v3.3.12)
### Added
- gotify: add support for setting content_type
- gotify: add support for setting content_type


## 3.3.11 (2022-05-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.10...v3.3.11)
### Fixed
- pyparsing: lock pyparsing to 2.4.7 to fix the webui log page ([#3443](https://github.com/Flexget/Flexget/issues/3443))


## 3.3.10 (2022-05-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.9...v3.3.10)
### Fixed
- magnetdl: Search api was severely broken

### Added
- [Discord Notifier](/Plugins/Notifiers/discord): `timestamp` support and rate-limit prevention


## 3.3.9 (2022-05-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.8...v3.3.9)

## 3.3.8 (2022-04-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.7...v3.3.8)

## 3.3.7 (2022-03-31)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.6...v3.3.7)

## 3.3.6 (2022-03-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.5...v3.3.6)
### Added
- sftp_list: add dirs_only option to exclude files from processing
- sftp_list - add dirs_only option to exclude files from entry parsing


## 3.3.5 (2022-03-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.4...v3.3.5)
### Fixed
- hebits: overhaul search plugin for new site
- cli templates: Fix crash when using `flexget templates` fix [#3377](https://github.com/Flexget/Flexget/issues/3377)

### Changed
- lostfilm: Don't abort task when there is an issue getting rss.


## 3.3.4 (2022-03-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.3...v3.3.4)

## 3.3.3 (2022-03-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.2...v3.3.3)
### Added
- *  magnetdl input / search plugin
- magnetdl input ([#3357](https://github.com/Flexget/Flexget/issues/3357))


## 3.3.2 (2022-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.1...v3.3.2)
### Fixed
- jinja: Fix `now` actually updating to current time. fix [#3373](https://github.com/Flexget/Flexget/issues/3373)


## 3.3.1 (2022-02-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.3.0...v3.3.1)
### Fixed
- anilist: fix crash when yuna.moe is unreacheable
- anilist: fix crash when yuna.moe is unreacheable
- scheduler: Ensure schedules running '*' tasks actually work. fix [#3369](https://github.com/Flexget/Flexget/issues/3369)

### Changed
- jinja: Make jinja variables available in different contexts more similar. (add 'now' and 'timedelta' everywhere)


## 3.3.0 (2022-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.18...v3.3.0)
### Changed
- from_transmission: Strip timezone info from datetimes

### Fixed
- transmission: Fix issue using multiple different transmission servers. fix [#3331](https://github.com/Flexget/Flexget/issues/3331)


## 3.2.18 (2022-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.17...v3.2.18)
### Added
- seen cli: add task options
- seen cli: add task options
- seen cli: add task options
- seen cli: add task options
- seen cli: add task options


## 3.2.17 (2022-02-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.16...v3.2.17)
### Fixed
- decompress: check module exists
- decompress: check module exists
- npo_watchlist: login fix


## 3.2.16 (2022-01-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.15...v3.2.16)
### Fixed
- qBittorrent: Avoid plugin error adding file
- qBittorrent: Avoid plugin error adding file


## 3.2.15 (2022-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.14...v3.2.15)
### Changed
- from_deluge: Stop populating deluge_pieces field to declutter --dump output
- add 540p quality


## 3.2.14 (2022-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.13...v3.2.14)
### Fixed
- free_space: Use keyword arguments to pass key_filename [#3323](https://github.com/Flexget/Flexget/issues/3323)
- free_space: Solve the problem that the remaining free space of the remote server cannot be obtained [#3323](https://github.com/Flexget/Flexget/issues/3323)


## 3.2.13 (2022-01-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.12...v3.2.13)

## 3.2.12 (2022-01-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.11...v3.2.12)
### Changed
- Upgrade --dump and --dump-config formatting


## 3.2.11 (2022-01-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.10...v3.2.11)
### Added
- *  free_space: Allow reversing logic to abort task when there is above a threshold of free space.
- free_space: abort_if: above/below ([#3293](https://github.com/Flexget/Flexget/issues/3293))


## 3.2.10 (2022-01-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.9...v3.2.10)
### Fixed
- imdb_list: Allow tvspecials when matching movies
- imdb_list: assume tvspecial
- api_bluray: Handle Invalid JSON
- api_bluray: Invalid JSON handle


## 3.2.9 (2022-01-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.8...v3.2.9)

## 3.2.8 (2022-01-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.7...v3.2.8)

## 3.2.7 (2021-12-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.6...v3.2.7)
### Changed
- aria2: add `add_extension` option for renaming
- aria2: allow settings via `set` plugin


## 3.2.6 (2021-12-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.5...v3.2.6)
### Added
- qbittorrent: Pass tag(s) when adding torrents to client
- qbittorrent: Pass tag(s) when adding torrents to client ([#3271](https://github.com/Flexget/Flexget/issues/3271))


## 3.2.5 (2021-12-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.4...v3.2.5)
### Fixed
- parsing: nested tasks reset selected parser prematurely
- parsing: nested parsing select
- parsing: nested parsing select

### Added
- `anilist`: Include more metadata (`al_date_start`, `al_date_end`, `mal_id`)
- asciffy and strip_symbols jinja filters
- normalize filter: add tests
- normalize filter


## 3.2.4 (2021-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.3...v3.2.4)

## 3.2.3 (2021-12-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.2...v3.2.3)

## 3.2.2 (2021-11-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.1...v3.2.2)

## 3.2.1 (2021-11-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.2.0...v3.2.1)
### Fixed
- imdb_list: cookie login field map ([#3255](https://github.com/Flexget/Flexget/issues/3255))


## 3.2.0 (2021-11-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.155...v3.2.0)
### Changed
- history: add a db cleanup for items over a year old

### Fixed
- status: Fix NotRenderableError crash on failed CLI fix [#3239](https://github.com/Flexget/Flexget/issues/3239)
- status: Fix NotRenderableError crash on status CLI


## 3.1.155 (2021-11-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.154...v3.1.155)
### Changed
- yaml_list: Sort important fields first in output (title, url)
- yaml_list: Adding an existing entry will now update that entry in the list
- yaml_list: Allow specifying file encoding
- from_emby: Properly handle 'types' option
- emby: Manage all media types in lists ([#3253](https://github.com/Flexget/Flexget/issues/3253))

### Fixed
- Fix issues with some plugins during re-runs caused by next_series_episodes. fix [#3254](https://github.com/Flexget/Flexget/issues/3254)
- pathscrub: prevent leavivng spaces at beginning/end of folders/filenames when there was an illegal character there


## 3.1.154 (2021-11-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.153...v3.1.154)
### Added
- imdb_list: change authenticate to cookies
- imdb_list: change authenticate to cookies

### Changed
- quality: Recognize 'dovi' as 'dolbyvision' color profile


## 3.1.153 (2021-11-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.152...v3.1.153)

## 3.1.152 (2021-11-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.151...v3.1.152)
### Added
- yaml_list: list plugin to load/save entries to yaml
- yaml_list: remove old interface
- yaml_list: quote url string
- yaml_list: add new test
- yaml: add yaml list
- yaml: get and save entry from yaml


## 3.1.151 (2021-11-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.150...v3.1.151)

## 3.1.150 (2021-11-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.149...v3.1.150)
### Fixed
- api_tvdb: fix crash from referencing non-existent original_name


## 3.1.149 (2021-10-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.148...v3.1.149)
### Fixed
- Correct from_piratebay torrent ranks


## 3.1.148 (2021-10-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.147...v3.1.148)

## 3.1.147 (2021-10-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.146...v3.1.147)
### Changed
- redirect_url: Switch method of redirection to work for Jackett and more types of redirects. fix [#3154](https://github.com/Flexget/Flexget/issues/3154)


## 3.1.146 (2021-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.145...v3.1.146)
### Fixed
- convert_magnet: Fix compatibility with older libtorrent


## 3.1.145 (2021-10-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.144...v3.1.145)
### Added
- Log filter plugin


## 3.1.144 (2021-10-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.143...v3.1.144)
### Fixed
- trakt_list: Support getting 'watched' 'shows' fix [#2760](https://github.com/Flexget/Flexget/issues/2760)


## 3.1.143 (2021-10-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.142...v3.1.143)
### Fixed
- imdb_lookup: Unescape ampersand character references in movie titles. fix [#3142](https://github.com/Flexget/Flexget/issues/3142)

### Changed
- status cli: Rename 'produced' column to 'entries' to clarify meaning. fix [#3047](https://github.com/Flexget/Flexget/issues/3047)


## 3.1.142 (2021-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.141...v3.1.142)
### Added
- Add python 3.10 support

### Fixed
- Remove leftover imports from colorclass. fix [#3205](https://github.com/Flexget/Flexget/issues/3205)


## 3.1.141 (2021-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.140...v3.1.141)
### Changed
- Upgrade a lot of dependencies
- Change library used to render colors (outside of logs) in the terminal
- Change library used to render tables in the terminal

### Fixed
- sftp_download - `to` property renders Jinja templates


## 3.1.140 (2021-10-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.139...v3.1.140)
### Fixed
- updated allyoulike plugin to account for site changes


## 3.1.139 (2021-10-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.138...v3.1.139)
### Added
- Add no_data_ignore to discover


## 3.1.138 (2021-10-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.137...v3.1.138)
### Fixed
- ettv rewriter magnet url selector
- Fix color-range matching

### Added
- Add force_recheck option for deluge


## 3.1.137 (2021-09-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.136...v3.1.137)
### Fixed
- update `ettv` download link selector
- set Manipulate to ignore rejected entries ([#3126](https://github.com/Flexget/Flexget/issues/3126))

### Changed
- `manipulate` ignores rejected entries


## 3.1.136 (2021-09-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.135...v3.1.136)
### Added
- content_filter: Add min_files and max_files options


## 3.1.135 (2021-08-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.134...v3.1.135)
### Fixed
- telegram: Fix crash due to bad db session management. fix [#3108](https://github.com/Flexget/Flexget/issues/3108)


## 3.1.134 (2021-08-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.133...v3.1.134)
### Fixed
- transmission: Restore compatibility with latest transmission-rpc release. fix [#3084](https://github.com/Flexget/Flexget/issues/3084)

### Changed
- [`series_remove`](/Plugins/series_remove):
    - Episode identifier is now optional
    - Optional `forget` parameter to remove from entire database (including `seen` plugin)
    - [Documented](/Plugins/series_remove)


## 3.1.133 (2021-07-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.132...v3.1.133)
### Added
- changelog link to release


## 3.1.132 (2021-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.131...v3.1.132)
### Fixed
- verbose log message in decompress plugin ([#3071](https://github.com/Flexget/Flexget/issues/3071))


## 3.1.131 (2021-06-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.130...v3.1.131)
### Fixed
- letterboxd: Handle no tmdb id
- letterboxd: Handle no tmdb id

### Changed
- Add `timestamp_finished` field to `from_rtorrent`
- lostfilm plugin: added new mirror


## 3.1.130 (2021-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.129...v3.1.130)
### Fixed
- lostfilm plugin: updated to support the latest site changes
- emby: allow emby connect login

### Changed
- emby: allow media discover

### Added
- jinja split year: Jinja split name and year
- jinja split year: Jinja split name and year


## 3.1.129 (2021-05-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.128...v3.1.129)
### Fixed
- emby: Research if first search fails
- imdb: parse new layout

### Added
- INPUT from_piratebay ([#3000](https://github.com/Flexget/Flexget/issues/3000))


## 3.1.128 (2021-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.127...v3.1.128)
### Fixed
- lostfilm: Fixed crash of the LostFilm plugin when page download failed


## 3.1.127 (2021-05-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.126...v3.1.127)
### Added
- support for solidtorrents to search
- support for Solidtorrents searches ([#2978](https://github.com/Flexget/Flexget/issues/2978))


## 3.1.126 (2021-05-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.125...v3.1.126)
### Fixed
- emby: ensure entry is matched with list item
- emby: ensure entry is matched with list item


## 3.1.125 (2021-05-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.124...v3.1.125)

## 3.1.124 (2021-05-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.123...v3.1.124)
### Fixed
- imdb_watchlist: Fix error while retrieving ratings
- Fix error while retrieving imdb_watchlist ratings


## 3.1.123 (2021-05-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.122...v3.1.123)
### Fixed
- emby: login and list matching
- emby: login and list matching

### Added
- parameterize: new plugin, which allows using results from one input to configure another input multiple times with different settings


## 3.1.122 (2021-05-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.121...v3.1.122)
### Changed
- lostfilm: heavy update

### Fixed
- api_tvdb: Fix crash when tvdb didn't have name

### Added
- quality: add color range component
- quality: add color range ([#2941](https://github.com/Flexget/Flexget/issues/2941))


## 3.1.121 (2021-05-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.120...v3.1.121)
### Fixed
- piratbay: invalid json response
- piratbay: invalid json response

### Changed
- series plugin settings override configure_series settings for the same show


## 3.1.120 (2021-05-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.119...v3.1.120)
### Fixed
- emby: strip year in search
- emby: strip year in search ([#2966](https://github.com/Flexget/Flexget/issues/2966))


## 3.1.119 (2021-05-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.118...v3.1.119)
### Fixed
- Fix crash from explain_sql with new sqlalchemy.


## 3.1.118 (2021-05-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.117...v3.1.118)
### Changed
- subliminal: Remove addic7ed from subliminal fallback providers
- Pyload: Support for Group Links
- Pyload: Support for Group Links
- Remove `ftp`, `socks5`, and `socks5h` as valid protocols to be proxied. fix [#2744](https://github.com/Flexget/Flexget/issues/2744)
- Switch some `daemon status` output from the log to the console. fix [#2748](https://github.com/Flexget/Flexget/issues/2748)

### Fixed
- alpharatio: handle invalid values
- alpharatio: handle invalid values
- alpharatio: handle invalid values
- emby: Handle no persist data
- emby: Handle no persist data
- emby: Handle no persist data
- pyload: Fix api detection of pyload vs pyload-ng
- Pyload: with packaging installed and/or with using pyload-ng


## 3.1.117 (2021-05-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.116...v3.1.117)
### Fixed
- api_bluray: Handle exception when fails to get content
- Handle exception when api_bluray fails to get content ([#2468](https://github.com/Flexget/Flexget/issues/2468))


## 3.1.116 (2021-05-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.115...v3.1.116)
### Fixed
- Fix talking to daemon started by task scheduler on windows. (really) fix [#2730](https://github.com/Flexget/Flexget/issues/2730)
- Fix talking to daemon started by task scheduler on windows. fix [#2730](https://github.com/Flexget/Flexget/issues/2730)


## 3.1.115 (2021-04-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.114...v3.1.115)
### Fixed
- qbittorrent: handle existing torrent. fix [#2701](https://github.com/Flexget/Flexget/issues/2701)
- qbittorrent: handle existing torrent ([#2942](https://github.com/Flexget/Flexget/issues/2942))
- telegram notifier: Handles chat migrations
- telegram notifier: Handles chat migrations
- telegram notifier: Handles chat migrations


## 3.1.114 (2021-04-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.113...v3.1.114)
### Fixed
- transmission: Handle rpc client exception
- transmission: Handle rpc client exception


## 3.1.113 (2021-04-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.112...v3.1.113)

## 3.1.112 (2021-04-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.111...v3.1.112)
### Changed
- lostfilm: added proxy support
- series: Make sure alternate_names get merged between configure_series and series configs

### Added
- Emby Components


## 3.1.111 (2021-04-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.110...v3.1.111)
### Fixed
- [Lostfilm Plugin] Upd ate regex according to new feed version ([#2912](https://github.com/Flexget/Flexget/issues/2912))


## 3.1.110 (2021-04-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.109...v3.1.110)

## 3.1.109 (2021-04-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.108...v3.1.109)
### Fixed
- Prevent problem using MAL with titles that were numbers. fix [#2901](https://github.com/Flexget/Flexget/issues/2901)

### Changed
- Prevent warning about deprecated 'limit' option in from_digest. fix [#2886](https://github.com/Flexget/Flexget/issues/2886)


## 3.1.108 (2021-04-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.107...v3.1.108)
### Fixed
- Transmission file skipping with main_file_only


## 3.1.107 (2021-03-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.106...v3.1.107)

## 3.1.106 (2021-03-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.105...v3.1.106)
### Added
- Add Telegram Input Plugin ([#2861](https://github.com/Flexget/Flexget/issues/2861))


## 3.1.105 (2021-03-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.104...v3.1.105)

## 3.1.104 (2021-02-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.103...v3.1.104)
### Fixed
- series - Added hook to add season to accepted season on any entry acceptance ([#2851](https://github.com/Flexget/Flexget/issues/2851))


## 3.1.103 (2021-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.102...v3.1.103)
### Fixed
- decompress: respect the --test flag. fix [#2853](https://github.com/Flexget/Flexget/issues/2853)
- torrentday: Allow uid as a number. Allow multiple categories.


## 3.1.102 (2021-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.101...v3.1.102)
### Fixed
- fix for telegram notifier
- Containment Test
- Fix for torrentday search


## 3.1.101 (2021-01-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.100...v3.1.101)

## 3.1.100 (2021-01-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.99...v3.1.100)
### Fixed
- sftp_upload: Create non-existing directories


## 3.1.99 (2021-01-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.98...v3.1.99)

## 3.1.98 (2021-01-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.97...v3.1.98)
### Fixed
- transmission: Fix file selection and renaming options for use with new transmission-rpc library. refs [#2798](https://github.com/Flexget/Flexget/issues/2798)
- quality: Make sure rejection message shows the required quality. fix [#2801](https://github.com/Flexget/Flexget/issues/2801)


## 3.1.97 (2021-01-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.96...v3.1.97)
### Fixed
- from_transmission: fix compatibility with new transmission-rpc library


## 3.1.96 (2021-01-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.95...v3.1.96)

## 3.1.95 (2021-01-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.94...v3.1.95)
### Fixed
- Transmission: Make host config option backwards compatible


## 3.1.94 (2021-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.93...v3.1.94)
### Fixed
- convert_magnet: Fix issues with newer libtorrent versions


## 3.1.93 (2020-12-31)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.92...v3.1.93)
### Fixed
- torznab: Fix None value in description
- torznab: Fix None value in description


## 3.1.92 (2020-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.91...v3.1.92)
### Changed
- transmission: Replace obsoleted and unmaintained transmissionrpc with transmission-rpc


## 3.1.91 (2020-12-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.90...v3.1.91)
### Fixed
- trakt_lookup: Fix crash when air time had seconds. fix [#2783](https://github.com/Flexget/Flexget/issues/2783)


## 3.1.90 (2020-11-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.89...v3.1.90)
### Changed
- API - Add type annotations to api module ([#2754](https://github.com/Flexget/Flexget/issues/2754))


## 3.1.89 (2020-11-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.88...v3.1.89)

## 3.1.88 (2020-11-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.87...v3.1.88)

## 3.1.87 (2020-11-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.86...v3.1.87)
### Changed
- Sonarr - Handle when the title or id is not found in the entry object ([#2780](https://github.com/Flexget/Flexget/issues/2780))


## 3.1.86 (2020-11-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.85...v3.1.86)

## 3.1.85 (2020-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.84...v3.1.85)
### Added
- transmission - Added possibility to bypass queue in transmission


## 3.1.84 (2020-11-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.83...v3.1.84)
### Added
- qBittorrent: Optional `skip_check` flag ([#2765](https://github.com/Flexget/Flexget/issues/2765))


## 3.1.83 (2020-11-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.82...v3.1.83)
### Fixed
- iptorrents: parse new search page redesign
- iptorrents: parse new search page redesign


## 3.1.82 (2020-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.81...v3.1.82)
### Fixed
- torrentz: Update to new domain.


## 3.1.81 (2020-10-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.80...v3.1.81)
### Added
- Python 3.9 support


## 3.1.80 (2020-10-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.79...v3.1.80)

## 3.1.79 (2020-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.78...v3.1.79)
### Fixed
- fix sqlalchemy error on startup introduced with last version


## 3.1.78 (2020-10-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.77...v3.1.78)

## 3.1.77 (2020-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.76...v3.1.77)
### Fixed
- `anilist`: Exception if field is not set on the site


## 3.1.76 (2020-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.75...v3.1.76)

## 3.1.75 (2020-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.74...v3.1.75)

## 3.1.74 (2020-10-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.73...v3.1.74)

## 3.1.73 (2020-10-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.72...v3.1.73)
### Changed
- manipulate: Added find_all option


## 3.1.72 (2020-10-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.71...v3.1.72)
### Added
- webui version 2.0.27
- webui version 2.0.26
- /user/token to check if you are logged in ([#2731](https://github.com/Flexget/Flexget/issues/2731))
- webui version 2.0.25
- webui version 2.0.24

### Changed
- add ettvcentral.com domain to ettv rewriter


## 3.1.71 (2020-09-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.70...v3.1.71)
### Fixed
- swagger API docs ([#2724](https://github.com/Flexget/Flexget/issues/2724))

### Added
- webui version 2.0.23


## 3.1.70 (2020-08-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.69...v3.1.70)
### Added
- webui version 2.0.22


## 3.1.69 (2020-08-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.67...v3.1.69)
### Added
- webui version 2.0.21
- webui version 2.0.20

### Fixed
- respect base_url on v1 ([#2717](https://github.com/Flexget/Flexget/issues/2717))


## 3.1.67 (2020-07-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.66...v3.1.67)
### Fixed
- filelist_api: NameError: name 'valid_extras' ([#2709](https://github.com/Flexget/Flexget/issues/2709))


## 3.1.66 (2020-06-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.65...v3.1.66)
### Added
- webui version 2.0.19


## 3.1.65 (2020-06-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.64...v3.1.65)
### Fixed
- Allow from_task plugin to run tasks marked as manual. fix [#2700](https://github.com/Flexget/Flexget/issues/2700)


## 3.1.64 (2020-06-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.63...v3.1.64)
### Added
- Added free parameter to iptorrents search plugin ([#2697](https://github.com/Flexget/Flexget/issues/2697))
- rutracker.org topic pages urlrewrite ([#2609](https://github.com/Flexget/Flexget/issues/2609))


## 3.1.63 (2020-06-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.62...v3.1.63)
### Fixed
- trakt_api - make sure get_db_actors always return a list. Closes [#2695](https://github.com/Flexget/Flexget/issues/2695)


## 3.1.62 (2020-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.61...v3.1.62)
### Fixed
- Make sure disable plugin works properly when used with 'from_task' plugin. fix [#2691](https://github.com/Flexget/Flexget/issues/2691)


## 3.1.61 (2020-06-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.60...v3.1.61)

## 3.1.60 (2020-06-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.59...v3.1.60)
### Changed
- Switch from flask-restplus to flask-restx


## 3.1.59 (2020-05-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.58...v3.1.59)

## 3.1.58 (2020-05-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.57...v3.1.58)
### Changed
- Fail entries instead of throwing a PluginError when Jinja templating fails for file operations plugins([#2685](https://github.com/Flexget/Flexget/issues/2685))


## 3.1.57 (2020-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.56...v3.1.57)

## 3.1.56 (2020-05-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.55...v3.1.56)

## 3.1.55 (2020-05-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.51...v3.1.55)
### Fixed
- newznab indexers imdb id usage
- torznab search should use the search_strings if available
- Updated lostfilm url and regexp

### Changed
- new search plugin for Filelist with API ([#2658](https://github.com/Flexget/Flexget/issues/2658))

### Added
- webui version 2.0.18
- webui version 2.0.17


## 3.1.51 (2020-04-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.50...v3.1.51)
### Fixed
- Removed pillow and pystray as dependencies ([#2652](https://github.com/Flexget/Flexget/issues/2652))
- removes warning when using sftp_download ([#2649](https://github.com/Flexget/Flexget/issues/2649))
- check for `title` in entry for `input_cache` upgrade. Closes [#2636](https://github.com/Flexget/Flexget/issues/2636)

### Added
- webui version 2.0.16


## 3.1.50 (2020-04-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.49...v3.1.50)

## 3.1.49 (2020-04-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.48...v3.1.49)
### Added
- from_transmission: Add field 'transmission_errorString' ([#2648](https://github.com/Flexget/Flexget/issues/2648))


## 3.1.48 (2020-04-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.47...v3.1.48)
### Fixed
- imdb_id usage in tmdb api


## 3.1.47 (2020-04-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.46...v3.1.47)
### Added
- *  ETTV rewriter plugin
- ETTV rewriter ([#2645](https://github.com/Flexget/Flexget/issues/2645))


## 3.1.46 (2020-03-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.45...v3.1.46)
### Fixed
- Fix crash related to missing packaging package. fix [#2641](https://github.com/Flexget/Flexget/issues/2641)


## 3.1.45 (2020-03-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.44...v3.1.45)
### Changed
- update pyload api (co-author: stefan.bischoff@9plus.de)


## 3.1.44 (2020-03-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.43...v3.1.44)
### Fixed
- Made tray icon opt in instead of opt out, by using `--enable-tray-icon`. Closes [#2633](https://github.com/Flexget/Flexget/issues/2633)
- moved the import of tray icon to only occur if not disabled. closes [#2633](https://github.com/Flexget/Flexget/issues/2633)

### Added
- qbittorent - Added ability to render `label` field. Closes [#2604](https://github.com/Flexget/Flexget/issues/2604)


## 3.1.43 (2020-03-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.42...v3.1.43)
### Changed
- added ability to disable tray icon. Closes [#2633](https://github.com/Flexget/Flexget/issues/2633)


## 3.1.42 (2020-03-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.41...v3.1.42)
### Added
- AniList: Option to filter by custom lists


## 3.1.41 (2020-03-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.40...v3.1.41)
### Fixed
- fix tray_icon image path by using relative path from file
- Don't crash when systray related imports fail. fix [#2629](https://github.com/Flexget/Flexget/issues/2629)


## 3.1.40 (2020-03-19)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.39...v3.1.40)

## 3.1.39 (2020-03-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.38...v3.1.39)

## 3.1.38 (2020-03-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.37...v3.1.38)

## 3.1.37 (2020-03-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.36...v3.1.37)
### Added
- webui version 2.0.15

### Changed
- anilist: Prevent duplicates and None values in alternate names


## 3.1.36 (2020-03-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.35...v3.1.36)

## 3.1.35 (2020-03-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.34...v3.1.35)
### Fixed
- cfscrape fixes


## 3.1.34 (2020-03-09)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.33...v3.1.34)
### Fixed
- cfscrape [#2614](https://github.com/Flexget/Flexget/issues/2614)


## 3.1.33 (2020-03-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.32...v3.1.33)
### Fixed
- Limit get requests so cloudflare challenge answers timely ([#2614](https://github.com/Flexget/Flexget/issues/2614))


## 3.1.32 (2020-03-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.31...v3.1.32)
### Added
- free_space: Add ability to use plugin on remote server


## 3.1.31 (2020-03-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.30...v3.1.31)
### Fixed
- guessit: Fix potential crash when name could not be found. fix [#2611](https://github.com/Flexget/Flexget/issues/2611)


## 3.1.30 (2020-02-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.29...v3.1.30)
### Changed
- filelist: adding missing 4k categories


## 3.1.29 (2020-02-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.28...v3.1.29)
### Added
- webui version 2.0.14


## 3.1.28 (2020-02-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.27...v3.1.28)

## 3.1.27 (2020-02-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.26...v3.1.27)
### Added
- webui version 2.0.13


## 3.1.26 (2020-02-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.25...v3.1.26)

## 3.1.25 (2020-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.24...v3.1.25)
### Fixed
- Fix trakt_lookup crash when looking up items where media type detection failed. fix [#2606](https://github.com/Flexget/Flexget/issues/2606)


## 3.1.24 (2020-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.23...v3.1.24)

## 3.1.23 (2020-02-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.22...v3.1.23)
### Fixed
- filelist login, changed set to list for entries ([#2603](https://github.com/Flexget/Flexget/issues/2603))
- trakt_lookup: lazy lookups can now be properly serialized fix [#2583](https://github.com/Flexget/Flexget/issues/2583)


## 3.1.22 (2020-02-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.21...v3.1.22)
### Added
- webui version 2.0.12


## 3.1.21 (2020-02-07)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.20...v3.1.21)
### Fixed
- convert to timezone aware datetime for execution time in the api
- convert to timezone aware datetime for status in the api

### Changed
- newznab: Allow searching all categories


## 3.1.20 (2020-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.19...v3.1.20)
### Added
- webui version 2.0.11


## 3.1.19 (2020-02-04)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.18...v3.1.19)
### Added
- json: Added plugin to take JSON file(s) as input.


## 3.1.18 (2020-02-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.17...v3.1.18)
### Fixed
- transmission: Prevent accidental downloading of magnet links


## 3.1.17 (2020-02-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.16...v3.1.17)
### Added
- webui version 2.0.10


## 3.1.16 (2020-02-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.15...v3.1.16)
### Fixed
- imdb_watchlist no longer crashes with empty lists


## 3.1.15 (2020-01-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.14...v3.1.15)
### Fixed
- entry_list: Coerce entries to a JSON serializable format before attempting to send them over the API. fix [#2582](https://github.com/Flexget/Flexget/issues/2582)

### Added
- webui version 2.0.9


## 3.1.14 (2020-01-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.13...v3.1.14)
### Fixed
- Prevent errors when rotating log file. fix [#2549](https://github.com/Flexget/Flexget/issues/2549)
- Don't double log messages when sending a command to a running daemon.


## 3.1.13 (2020-01-25)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.12...v3.1.13)

## 3.1.12 (2020-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.11...v3.1.12)
### Fixed
- Fix some issues with serializing lazy lookups.


## 3.1.11 (2020-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.10...v3.1.11)

## 3.1.10 (2020-01-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.9...v3.1.10)
### Fixed
- Make sure color codes are stripped from log messages over IPC. fix [#2558](https://github.com/Flexget/Flexget/issues/2558)


## 3.1.9 (2020-01-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.8...v3.1.9)
### Changed
- yts: YTS plugin now provides better quality info and movie id fields. fix [#2542](https://github.com/Flexget/Flexget/issues/2542)

### Fixed
- newznab: Fix crash when searching for entries without imdb_id. fix [#2543](https://github.com/Flexget/Flexget/issues/2543)
- series: Prevent crashes when begin episode did not match identified_by type for the series. fix [#2362](https://github.com/Flexget/Flexget/issues/2362)


## 3.1.8 (2020-01-16)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.7...v3.1.8)
### Fixed
- lostfilm http -> https in URLs ([#2576](https://github.com/Flexget/Flexget/issues/2576))


## 3.1.7 (2020-01-15)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.6...v3.1.7)
### Fixed
- Fix `TimeoutError: result expired` when piping daemon output to 'less' over ipc
- Make sure log colors are stripped when redirecting output.


## 3.1.6 (2020-01-14)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.5...v3.1.6)
### Added
- webui version 2.0.8


## 3.1.5 (2020-01-13)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.4...v3.1.5)
### Fixed
- tvmaze: make sure lookups prefer using IDs rather than show names
- anilist: `al_list_status` value ([#2566](https://github.com/Flexget/Flexget/issues/2566))

### Added
- webui version 2.0.7
- webui version 2.0.6


## 3.1.4 (2020-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.3...v3.1.4)
### Added
- webui version 2.0.5
- api: add /schema/ endpoint for use by the config editor


## 3.1.3 (2020-01-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.2...v3.1.3)
### Added
- webui version 2.0.4
- webui version 2.0.3

### Fixed
- hebits - Fixed entry attributes


## 3.1.2 (2020-01-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.1...v3.1.2)
### Fixed
- v1/api redirect ([#2563](https://github.com/Flexget/Flexget/issues/2563))


## 3.1.1 (2020-01-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.1.0...v3.1.1)
### Added
- Hebits search plugin ([#2559](https://github.com/Flexget/Flexget/issues/2559))
- webui version 2.0.2

### Changed
- Prevent guessit from using 'regex' module over stdlib 're'


## 3.1.0 (2020-01-06)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.31...v3.1.0)
### Added
- webui version 2.0.1


## 3.0.31 (2020-01-03)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.30...v3.0.31)
### Fixed
- utorrent: Fix crash in logging fix [#2555](https://github.com/Flexget/Flexget/issues/2555)


## 3.0.30 (2020-01-02)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.29...v3.0.30)
### Changed
- Colorize entry action in logs ([#2541](https://github.com/Flexget/Flexget/issues/2541))


## 3.0.29 (2020-01-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.28...v3.0.29)
### Changed
- trakt_calendar: automatically handle more than 31 days
- trakt_calendar: automatically handle more than 31 days


## 3.0.28 (2019-12-30)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.27...v3.0.28)
### Fixed
- Properly parse timestamp in log api ([#2548](https://github.com/Flexget/Flexget/issues/2548))
- Generate a proper media id for movies and series

### Added
- Movie list and Entry list batch remove endpoints ([#2545](https://github.com/Flexget/Flexget/issues/2545))

### Changed
- Allow trakt lookup api without title ([#2547](https://github.com/Flexget/Flexget/issues/2547))


## 3.0.27 (2019-12-29)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.26...v3.0.27)
### Fixed
- Add overview to tmdb_lookup ([#2546](https://github.com/Flexget/Flexget/issues/2546))


## 3.0.26 (2019-12-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.25...v3.0.26)
### Fixed
- Restore logging import in check_subtitles plugin
- Fix loglevel defaulting to INFO for daemon.


## 3.0.25 (2019-12-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.24...v3.0.25)

## 3.0.24 (2019-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.23...v3.0.24)
### Fixed
- --help works when specifying -c as well. fix [#1372](https://github.com/Flexget/Flexget/issues/1372)
- deluge: Prevent crash when there was an error adding a magnet to deluge. fix [#2469](https://github.com/Flexget/Flexget/issues/2469)
- filesystem: Prevent crashing after a directory is removed. fix [#2526](https://github.com/Flexget/Flexget/issues/2526)


## 3.0.23 (2019-12-24)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.22...v3.0.23)
### Fixed
- discover: Using the 'limit' option works even if search plugin returns non-list iterables
- next_series_episode within discover properly searches for next episode on reruns. fix [#2370](https://github.com/Flexget/Flexget/issues/2370)


## 3.0.22 (2019-12-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.21...v3.0.22)
### Added
- from_task: New input plugin which runs another task

### Fixed
- trakt_calendar: correctly set title and url to avoid incorrect duplication
- trakt_calendar: correctly set title and url for episodes


## 3.0.21 (2019-12-22)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.20...v3.0.21)
### Fixed
- sftp: Fix crash due to missing logging import. fix [#2538](https://github.com/Flexget/Flexget/issues/2538)

### Added
- Implement Gotify notification plugin


## 3.0.20 (2019-12-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.19...v3.0.20)
### Fixed
- Fix crash on startup when there is no sys.stdout (pythonw). This fixes flexget-headless regression from 3.0.19

### Changed
- Crash reports will now be created alongside the logfile, rather than config file


## 3.0.19 (2019-12-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.18...v3.0.19)
### Changed
- Logging system has been changed to Loguru


## 3.0.18 (2019-12-18)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.17...v3.0.18)
### Added
- pending list batch operation and deletion endpoint ([#2535](https://github.com/Flexget/Flexget/issues/2535))


## 3.0.17 (2019-12-17)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.16...v3.0.17)
### Changed
- irc plugin configuration supports password


## 3.0.16 (2019-12-12)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.15...v3.0.16)
### Changed
- Support qBittorrent v4.1+, fixes [#2522](https://github.com/Flexget/Flexget/issues/2522) ([#2525](https://github.com/Flexget/Flexget/issues/2525))

### Fixed
- qBittorrent API adresses


## 3.0.15 (2019-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.14...v3.0.15)
### Changed
- `thetvdb_lookup` - Always have the main poster as the first entry of `tvdb_posters` ([#2524](https://github.com/Flexget/Flexget/issues/2524))


## 3.0.14 (2019-12-10)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.13...v3.0.14)
### Fixed
- deluge: Handle and report connection errors instead of crashing. fix [#2521](https://github.com/Flexget/Flexget/issues/2521)
- deluge: Don't crash when username/password isn't specified. fix [#2523](https://github.com/Flexget/Flexget/issues/2523)


## 3.0.13 (2019-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.12...v3.0.13)
### Fixed
- web server inserts base_url into webui v2 ([#2518](https://github.com/Flexget/Flexget/issues/2518))


## 3.0.12 (2019-12-01)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.11...v3.0.12)
### Fixed
- even more check. Closes [#2507](https://github.com/Flexget/Flexget/issues/2507) ([#2513](https://github.com/Flexget/Flexget/issues/2513))


## 3.0.11 (2019-11-28)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.10...v3.0.11)
### Added
- Symlink plugin now supports rename option like move does

### Fixed
- set utf-8 as default encoding for RotatingFileHandler ([#2510](https://github.com/Flexget/Flexget/issues/2510))
- check for header. Closes [#2507](https://github.com/Flexget/Flexget/issues/2507) ([#2512](https://github.com/Flexget/Flexget/issues/2512))
- check for 'X-Limit-App-Reset' header. Closes [#2507](https://github.com/Flexget/Flexget/issues/2507) ([#2511](https://github.com/Flexget/Flexget/issues/2511))


## 3.0.10 (2019-11-27)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.9...v3.0.10)
### Changed
- update Dockerfile to use python3 and add webUI v2


## 3.0.9 (2019-11-23)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.8...v3.0.9)
### Fixed
- content_size: Don't crash on non-string description field.


## 3.0.8 (2019-11-21)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.7...v3.0.8)

## 3.0.7 (2019-11-20)
[all commits](https://github.com/Flexget/Flexget/compare/v3.0.6...v3.0.7)
### Fixed
- tvdb: Fix crash getting directors
- AlphaRatio: category mapping update


## 3.0.6 (2019-11-19)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.5...v3.0.6)
### Fixed
- Fixed issue [#2351](https://github.com/Flexget/Flexget/issues/2351) with new argenteam API ([#2474](https://github.com/Flexget/Flexget/issues/2474))

### Added
- Support Python 3.8


## 3.0.5 (2019-11-17)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.4...3.0.5)
### Fixed
- filesystem: Make sure 'location' field is a string. fix [#2496](https://github.com/Flexget/Flexget/issues/2496)


## 3.0.4 (2019-11-16)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.3...3.0.4)

## 3.0.3 (2019-11-15)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.2...3.0.3)
### Fixed
- Prevent crashes on PirateBay plugin when scanning ads
- Replace folder.walk with folder.rglob in exist ([#2495](https://github.com/Flexget/Flexget/issues/2495))


## 3.0.2 (2019-11-14)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.1...3.0.2)
### Added
- scheduler: Add 'jitter' option to slightly randomize scheduled execution times.


## 3.0.1 (2019-11-12)
[all commits](https://github.com/Flexget/Flexget/compare/3.0.0...3.0.1)
### Fixed
- Switch debug-info plugin to use pathlib. fix [#2491](https://github.com/Flexget/Flexget/issues/2491)
- transmission: fix path setting after 3.0


## 3.0.0 (2019-11-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.35...3.0.0)
### Changed
- Dropping python2 support


## 2.21.35 (2019-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.34...2.21.35)

## 2.21.34 (2019-11-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.33...2.21.34)
### Fixed
- Make sure exceptions during generator inputs are handled properly.


## 2.21.33 (2019-11-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.32...2.21.33)
### Fixed
- next_trakt_episodes: fix 'aired' context


## 2.21.32 (2019-10-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.31...2.21.32)
### Added
- *  added ability to updated variables via patch. closes [#2464](https://github.com/Flexget/Flexget/issues/2464)
- added ability to updated variables via patch. closes [#2464](https://github.com/Flexget/Flexget/issues/2464) ([#2470](https://github.com/Flexget/Flexget/issues/2470))


## 2.21.31 (2019-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.30...2.21.31)
### Fixed
- *  exists_movie support movie same name different year
- exists_movie support movie same name different year ([#2455](https://github.com/Flexget/Flexget/issues/2455))
- horriblesubs: remove dependence on cfscrape library (cfscraper plugin can be used if needed)
- remove horriblesubs scraper in favour of cfscraper plugin


## 2.21.30 (2019-10-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.29...2.21.30)
### Added
- passthepopcorn sort by individual torrents
- passthepopcorn sort by individual torrents


## 2.21.29 (2019-10-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.28...2.21.29)
### Fixed
- betaseries_list: Update to comply with betaseries API change


## 2.21.28 (2019-10-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.27...2.21.28)
### Added
- Input Plugin for Anilist


## 2.21.27 (2019-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.26...2.21.27)
### Fixed
- bad import on yts site
- regexp: Fix edge cases with 'rest' operation
- bad import on yts site


## 2.21.26 (2019-10-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.25...2.21.26)
### Fixed
- python 3 support to yts site component
- python 3 support to yts site component


## 2.21.25 (2019-10-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.24...2.21.25)
### Fixed
- deluge: Fix log messages for actions other than adding. fix [#2427](https://github.com/Flexget/Flexget/issues/2427)


## 2.21.24 (2019-10-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.23...2.21.24)
### Added
- Allow to add paused torrents to qbittorrent


## 2.21.23 (2019-09-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.22...2.21.23)

## 2.21.22 (2019-09-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.21...2.21.22)
### Fixed
- trakt_list: Skip invalid items. fix [#2445](https://github.com/Flexget/Flexget/issues/2445)


## 2.21.21 (2019-09-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.20...2.21.21)

## 2.21.20 (2019-09-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.19...2.21.20)
### Fixed
- decompress: Fix error reporting when extraction failed.
- thetvdb component retrieve first aired date

### Changed
- Revert " Update versions on many dependencies"


## 2.21.19 (2019-09-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.18...2.21.19)

## 2.21.18 (2019-08-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.17...2.21.18)
### Fixed
- thetvdb component retrieve first aired date
- thetvdb component retrieve first aired date


## 2.21.17 (2019-08-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.16...2.21.17)

## 2.21.16 (2019-08-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.15...2.21.16)
### Changed
- descargas2020: Updated to new domain


## 2.21.15 (2019-07-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.14...2.21.15)
### Changed
- Add pagination headers to history api even if no items are present


## 2.21.14 (2019-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.13...2.21.14)
### Fixed
- debug-info: Oops, pathlib isn't available on python 2. fix [#2420](https://github.com/Flexget/Flexget/issues/2420)


## 2.21.13 (2019-07-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.12...2.21.13)
### Fixed
- deluge: Prevent crash when set plugin failed to render some deluge settings. fix [#2419](https://github.com/Flexget/Flexget/issues/2419)
- anidb_list: Prevent crash when 'pass' is not specified. fix [#2418](https://github.com/Flexget/Flexget/issues/2418)

### Changed
- notify: All config fields will be attempted to render even after one fails. ref [#2406](https://github.com/Flexget/Flexget/issues/2406)


## 2.21.12 (2019-07-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.11...2.21.12)
### Added
- Add `debug-info` command to get info about current flexget install for debugging.


## 2.21.11 (2019-07-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.10...2.21.11)

## 2.21.10 (2019-06-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.9...2.21.10)
### Fixed
- trakt_list: Make strip_dates and language options work together. fix [#2417](https://github.com/Flexget/Flexget/issues/2417)


## 2.21.9 (2019-06-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.8...2.21.9)

## 2.21.8 (2019-06-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.7...2.21.8)
### Added
- thetvdb_list: Add 'language' option


## 2.21.7 (2019-06-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.6...2.21.7)
### Added
- jinja tests: added tests for filesystem: fs_file, fs_dir, fs_link


## 2.21.6 (2019-06-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.5...2.21.6)
### Fixed
- api_bluray: Fix blu-ray estimator crash on certain movies. fix [#2407](https://github.com/Flexget/Flexget/issues/2407)

### Added
- transmission plugin: added ability to move torrent data to new location
- transmission plugin: added ability to move torrent data to new location


## 2.21.5 (2019-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.4...2.21.5)

## 2.21.4 (2019-06-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.3...2.21.4)
### Fixed
- Make sure bluray release estimates are dates (without times). fix [#2405](https://github.com/Flexget/Flexget/issues/2405)


## 2.21.3 (2019-06-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.2...2.21.3)
### Changed
- api_bluray: Release date will use the year of the movie when no explicit date is given. fix [#2401](https://github.com/Flexget/Flexget/issues/2401)


## 2.21.2 (2019-05-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.1...2.21.2)
### Fixed
- Disable broken torrentz2 url rewriting. refs [#2307](https://github.com/Flexget/Flexget/issues/2307) fix [#2363](https://github.com/Flexget/Flexget/issues/2363)


## 2.21.1 (2019-05-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.21.0...2.21.1)
### Fixed
- rss: Prevent potential crash with group_links option. fix [#2361](https://github.com/Flexget/Flexget/issues/2361)
- proxy: Proxy plugin now affects configure_series plugin. fix [#2382](https://github.com/Flexget/Flexget/issues/2382)
- scan_imdb: Prevent crash when description field is None. fix [#2385](https://github.com/Flexget/Flexget/issues/2385)


## 2.21.0 (2019-05-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.28...2.21.0)
### Fixed
- imdb_watchlist: Allow longer user IDs in config. fix [#2397](https://github.com/Flexget/Flexget/issues/2397)
- Include ordered headers to prevent CloudScraper from hitting ReCaptcha


## 2.20.28 (2019-05-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.27...2.20.28)
### Added
- Add `limit` plugin. Limits the number of entries created by an input.
- from_transmission: Add 'transmission_error_state'
- from_transmission: Add 'transmission_error_state'


## 2.20.27 (2019-05-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.26...2.20.27)

## 2.20.26 (2019-05-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.25...2.20.26)
### Fixed
- torznab: Properly handle RequestExceptions. fix [#2384](https://github.com/Flexget/Flexget/issues/2384)

### Changed
- trakt_list: Add 'limit' option


## 2.20.25 (2019-05-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.24...2.20.25)
### Changed
- cfscraper: Replace cfscrape by cloudscraper

### Added
- Add torznab search plugin


## 2.20.24 (2019-04-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.23...2.20.24)
### Added
- slack notifier: Allow buttons/actions

### Fixed
- descargas2020: fix url rewriting. fix [#2377](https://github.com/Flexget/Flexget/issues/2377)


## 2.20.23 (2019-04-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.22...2.20.23)

## 2.20.22 (2019-04-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.21...2.20.22)
### Fixed
- series: Fix regression causing crash on python 2 with non-ascii alternate names fix [#2373](https://github.com/Flexget/Flexget/issues/2373)


## 2.20.21 (2019-04-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.20...2.20.21)
### Added
- kitsu: Add 'type' option
- types to kitsu input


## 2.20.20 (2019-04-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.19...2.20.20)
### Changed
- Update version requirements for sqlalchemy and urllib3

## 2.20.19 (2019-04-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.18...2.20.19)
### Fixed
- rutracker: Remove obsolete mirror
- proxy: Allow socks5h proxies to pass config validation. fix [#2364](https://github.com/Flexget/Flexget/issues/2364)

### Changed
- crossmatch: Add case_sensitive option


## 2.20.18 (2019-04-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.17...2.20.18)
### Changed
- imdb: Recognize 8-digit imdb IDs.


## 2.20.17 (2019-03-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.16...2.20.17)
### Fixed
- cronitor typos


## 2.20.16 (2019-03-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.15...2.20.16)

## 2.20.15 (2019-03-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.14...2.20.15)
### Fixed
- guessit: Fix 10bit quality detection
- guessit: Fix r5 detection
- guessit: Fix webrip quality parsing on repacks/propers. ref [#2348](https://github.com/Flexget/Flexget/issues/2348)


## 2.20.14 (2019-03-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.13...2.20.14)
### Fixed
- typo in fuzer plugin


## 2.20.13 (2019-03-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.12...2.20.13)
### Fixed
- guessit: Change to lowercase 'rip' in comparison since all properties are normalized, fixes [#2348](https://github.com/Flexget/Flexget/issues/2348) ([#2349](https://github.com/Flexget/Flexget/issues/2349))


## 2.20.12 (2019-03-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.11...2.20.12)
### Fixed
- sort_by: Make sure this plugin runs first, before other filter plugins.


## 2.20.11 (2019-03-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.10...2.20.11)
### Fixed
- piratebay: Fix crash in tpb plugin when trying to sort search results. fix [#2347](https://github.com/Flexget/Flexget/issues/2347)


## 2.20.10 (2019-03-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.9...2.20.10)
### Fixed
- irc: Allow extra config keys again. Some trackers require them.


## 2.20.9 (2019-03-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.8...2.20.9)
### Fixed
- torrent_cache: Disable built-in status as this plugin is currently broken
- irc: Error on config validation with bad regex instead of crashing
- irc: Don't allow extra keys in config

### Changed
- irc: Allow specifying both task and task_re at same time in config


## 2.20.8 (2019-03-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.7...2.20.8)
### Changed
- trakt_list: add support for popular/trending lists


## 2.20.7 (2019-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.6...2.20.7)
### Changed
- guessit parser: add support for dd+5.1 quality


## 2.20.6 (2019-02-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.5...2.20.6)
### Fixed
- transmission: Strips trailing slashes from 'path' refs [#2131](https://github.com/Flexget/Flexget/issues/2131)


## 2.20.5 (2019-02-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.4...2.20.5)
### Changed
- `set` plugin can now set entry fields to types other than string
- `set` plugin can now set entry fields to types other than string.


## 2.20.4 (2019-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.3...2.20.4)

## 2.20.3 (2019-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.2...2.20.3)

## 2.20.2 (2019-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.1...2.20.2)
### Fixed
- guessit_parser: Fix special detection in some cases. refs [#2340](https://github.com/Flexget/Flexget/issues/2340)
- remember_rejected: Fix crash when using CLI. fix [#2339](https://github.com/Flexget/Flexget/issues/2339)
- from_transmission: Include date_done field for torrents that were already complete when added to transmission


## 2.20.1 (2019-02-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.20.0...2.20.1)

## 2.20.0 (2019-02-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.6...2.20.0)
deluge and transmission plugins have both been given the ability to control (remove/pause/resume) torrents already loaded in the client. clean_transmission is now deperecated in favor of these features. See [this](/Cookbook/TorrentCleanup) recipe.

Many deluge/transmission option names were also tweaked. See [UpgradeActions](/UpgradeActions#2200-20190211)

### Fixed
- irc: Fix ImportError crash for irc CLI

### Changed
- deluge: Add config_path option which can be used to find auth file
- deluge: Add underscores between words in multi-word options
- deluge: Add `action` option to allow remove/pause/resume of loaded torrents
- clean_transmission: This plugin has been deprecated
- transmission: Added underscores between words in multi-word options
- transmission: Added `action` option, to allow pause/resume/remove/purge of torrents in transmission
- from_transmission: onlycomplete option changed to only_complete, now False by default
- from_transmission: Now provides more info in `transmission_` prefixed fields
- from_deluge: Remove `keys` option
- from_deluge: Always provide all info from deluge in standardized `deluge_` prefixed fields


## 2.19.6 (2019-02-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.5...2.19.6)

## 2.19.5 (2019-02-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.4...2.19.5)
### Fixed
- seen forget CLI [#2333](https://github.com/Flexget/Flexget/issues/2333)
- descargas2020: Fix requests exception handling. fix [#2332](https://github.com/Flexget/Flexget/issues/2332)


## 2.19.4 (2019-02-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.3...2.19.4)
### Removed
- Eliminate rpc timeout. Remove --timeout option

### Fixed
- Prevent crashing when guessit parsing fails.


## 2.19.3 (2019-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.2...2.19.3)

## 2.19.2 (2019-02-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.1...2.19.2)
### Fixed
- Give traceback with ctrl-c when debugging

### Added
- radarr_list plugin


## 2.19.1 (2019-02-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.19.0...2.19.1)

## 2.19.0 (2019-01-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.13...2.19.0)
### Changed
- Removed internal sorting from discover plugin.
- Removed internal sorting from series plugin.


## 2.18.13 (2019-01-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.12...2.18.13)
### Fixed
- guessit: Prevent an exception in Guessit from crashing the parser


## 2.18.12 (2019-01-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.11...2.18.12)
### Changed
- sort_by: Allow jinja expressions for field.
- sort_by: Allow sorting on multiple fields.


## 2.18.11 (2019-01-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.10...2.18.11)

## 2.18.10 (2019-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.9...2.18.10)
### Added
- qbittorrent: speed limit support


## 2.18.9 (2019-01-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.8...2.18.9)

## 2.18.8 (2019-01-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.7...2.18.8)

## 2.18.7 (2019-01-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.6...2.18.7)

## 2.18.6 (2019-01-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.5...2.18.6)
### Fixed
- Address import error, fixes [#2304](https://github.com/Flexget/Flexget/issues/2304)


## 2.18.5 (2019-01-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.4...2.18.5)

## 2.18.4 (2019-01-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.3...2.18.4)

## 2.18.3 (2019-01-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.2...2.18.3)
### Added
- Add torrentz2 search/urlrewrite plugin ([#2296](https://github.com/Flexget/Flexget/issues/2296))

### Removed
- Remove old, long deprecated config validation system.

### Fixed
- Make sure from_deluge works from inside other plugins


## 2.18.2 (2019-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.1...2.18.2)

## 2.18.1 (2019-01-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.18.0...2.18.1)

## 2.18.0 (2019-01-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.25...2.18.0)
### Added
- trakt_next_episode - 'aired' context ([#1721](https://github.com/Flexget/Flexget/issues/1721))

### Changed
- Enable python 3.7 compatibility ([#2225](https://github.com/Flexget/Flexget/issues/2225))


## 2.17.25 (2019-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.24...2.17.25)
### Added
- "Airing Status" filter to MyAnimeList ([#2290](https://github.com/Flexget/Flexget/issues/2290))


## 2.17.24 (2018-12-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.23...2.17.24)
### Fixed
- trakt_list: added pagination handling, fixes [#2254](https://github.com/Flexget/Flexget/issues/2254)


## 2.17.23 (2018-12-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.22...2.17.23)
### Fixed
- quality metainfo: force quality field to Quality object during metainfo phase, fixes [#2242](https://github.com/Flexget/Flexget/issues/2242) ([#2288](https://github.com/Flexget/Flexget/issues/2288))
- descargas2020: updated url scraping
- guessit parser: Added a validity check for parsed series name


## 2.17.22 (2018-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.21...2.17.22)
### Added
- medusa plugin ([#2282](https://github.com/Flexget/Flexget/issues/2282))


## 2.17.21 (2018-12-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.20...2.17.21)
### Fixed
- npo_watchlist: Update for website changes.


## 2.17.20 (2018-12-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.19...2.17.20)
### Fixed
- torrentday: Fix finding seeders and leechers.
- torrentday: Fix no results.


## 2.17.19 (2018-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.18...2.17.19)
### Fixed
- Python 3.7: get rid of time.clock DeprecationWarning
- kodi: changed from GET to POST to accommodate v18 changes, fixes [#2210](https://github.com/Flexget/Flexget/issues/2210)

### Changed
- added --timeout to manager arguments (default 5 minutes)

### Added
- new notifier/Discord plugin ([#2275](https://github.com/Flexget/Flexget/issues/2275))


## 2.17.18 (2018-12-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.17...2.17.18)

## 2.17.17 (2018-12-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.16...2.17.17)
### Fixed
- Fix torrentday plugin. fix [#2105](https://github.com/Flexget/Flexget/issues/2105)


## 2.17.16 (2018-12-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.15...2.17.16)
### Fixed
- update url to match current hliang url ([#2260](https://github.com/Flexget/Flexget/issues/2260))
- sftp plugin doesn't properly handle paths with characters not allowed in normal URLs.


## 2.17.15 (2018-11-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.14...2.17.15)

## 2.17.14 (2018-11-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.13...2.17.14)
### Changed
- torrentleech: Show reasonable error if login to to torrentleech.org fails ([#2256](https://github.com/Flexget/Flexget/issues/2256))

### Added
- nyaa: add missing categories, add seed/leech info, add info_hash, add content_size


## 2.17.13 (2018-11-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.12...2.17.13)
### Fixed
- deluge: Disconnect from deluge when complete. fix [#2255](https://github.com/Flexget/Flexget/issues/2255)


## 2.17.12 (2018-11-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.11...2.17.12)
### Fixed
- passthepopcorn: no longer crashes when cookie is invalid


## 2.17.11 (2018-11-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.10...2.17.11)

## 2.17.10 (2018-11-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.9...2.17.10)
### Fixed
- Fix potential crashes with guessit parser. fix [#2249](https://github.com/Flexget/Flexget/issues/2249)

### Changed
- rtorrent: replaced d.multicall with d.multicall2 since it's been deprecated since 0.9.0, Fixes [#2239](https://github.com/Flexget/Flexget/issues/2239)


## 2.17.9 (2018-11-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.8...2.17.9)
### Changed
- guessit: upgraded to 3.0.3


## 2.17.8 (2018-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.7...2.17.8)
### Changed
- Swap out GPL SGCITransport implementation for public domain one in rtorrent plugin


## 2.17.7 (2018-11-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.6...2.17.7)
### Fixed
- trakt_list: fix `coercing to Unicode: need string or buffer, int found` for translations


## 2.17.6 (2018-10-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.5...2.17.6)
### Fixed
- trakt_list: KeyError on trakt_movie_id


## 2.17.5 (2018-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.4...2.17.5)
### Fixed
- npo_watchlist: no longer crashes when a series cannot be found

### Changed
- anidb_list: custom user-agent is no longer set for the whole task
- passthepopcorn: Skip movie year validation if imdb_id is set/used


## 2.17.4 (2018-10-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.3...2.17.4)
### Fixed
- form plugin will respect user-agent set for the task. fix [#2238](https://github.com/Flexget/Flexget/issues/2238)


## 2.17.3 (2018-10-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.2...2.17.3)

## 2.17.2 (2018-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.1...2.17.2)
### Changed
- Allow deluge plugin to unset labels by setting 'No Label'


## 2.17.1 (2018-10-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.17.0...2.17.1)
### Fixed
- Fix deluge plugin crashes with new deluge-client implementation. fix [#2233](https://github.com/Flexget/Flexget/issues/2233)


## 2.17.0 (2018-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.16.3...2.17.0)
### Changed
- Switch deluge plugin to use deluge-client available in pypi.

### Fixed
- Catch timeouts getting imdb_list contents. fix [#2114](https://github.com/Flexget/Flexget/issues/2114)


## 2.16.3 (2018-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.16.2...2.16.3)
### Fixed
- ugly fix for another command line crash
- command line parsing crashing in some situations


## 2.16.2 (2018-10-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.16.1...2.16.2)
### Fixed
- anidb_list ([#2219](https://github.com/Flexget/Flexget/issues/2219))


## 2.16.1 (2018-10-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.16.0...2.16.1)

## 2.16.0 (2018-10-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.15.2...2.16.0)
### Changed
- Convert form plugin to use mechanicalsoup rather than mechanize. ([#2224](https://github.com/Flexget/Flexget/issues/2224))
- Allow variables to be defined directly in config
- Allow variables plugin to replace arbitrary sections of config


## 2.15.2 (2018-10-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.15.1...2.15.2)
### Changed
- RSS: Add option to escape unescaped ampersands (can fix some invalid feeds)


## 2.15.1 (2018-10-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.15.0...2.15.1)
### Fixed
- parsing: a movie is only properly parsed if it has a name, fixes [#2214](https://github.com/Flexget/Flexget/issues/2214)
- *  series: save entry state before metainfo phase to avoid lazy lookups during backlog (timeframe), fixes [#1000](https://github.com/Flexget/Flexget/issues/1000)

### Changed
- betaseries: recommends the use of the HTTPS endpoint. Edited the plugin accordingly.
- qualities: added support for channels in dtshd and truehd audio codecs ([#2217](https://github.com/Flexget/Flexget/issues/2217))


## 2.15.0 (2018-10-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.25...2.15.0)
### Changed
- exists_series: Changed rejection message to "episode already exists" since it has nothing to do with propers, closes [#1902](https://github.com/Flexget/Flexget/issues/1902) ([#2212](https://github.com/Flexget/Flexget/issues/2212))

### Fixed
- *  scheduler: the scheduler now uses a separate DB-file to avoid DB locks, fixes [#2205](https://github.com/Flexget/Flexget/issues/2205), fixes [#2025](https://github.com/Flexget/Flexget/issues/2025), maybe related [#2198](https://github.com/Flexget/Flexget/issues/2198), fixes [#1371](https://github.com/Flexget/Flexget/issues/1371)
- *  simple_persistence: Any value that cannot be decoded will simply be removed, fixes [#2154](https://github.com/Flexget/Flexget/issues/2154), fixes [#2101](https://github.com/Flexget/Flexget/issues/2101), fixes [#2031](https://github.com/Flexget/Flexget/issues/2031), fixes [#1176](https://github.com/Flexget/Flexget/issues/1176), fixes [#1788](https://github.com/Flexget/Flexget/issues/1788)


## 2.14.25 (2018-10-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.24...2.14.25)
### Fixed
- subliminal: chardet failing to guess encoding no longer crashes the plugin, fixes [#2145](https://github.com/Flexget/Flexget/issues/2145) ([#2207](https://github.com/Flexget/Flexget/issues/2207))


## 2.14.24 (2018-09-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.23...2.14.24)

## 2.14.23 (2018-09-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.22...2.14.23)
### Fixed
- letterboxd - Fix query for next page link ([#2206](https://github.com/Flexget/Flexget/issues/2206)). Closes [#2194](https://github.com/Flexget/Flexget/issues/2194)


## 2.14.22 (2018-09-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.21...2.14.22)
### Fixed
- General usage of regex updated to match Py3.7


## 2.14.21 (2018-09-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.20...2.14.21)
### Fixed
- 1337x: updated to match new html structure


## 2.14.20 (2018-09-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.19...2.14.20)
### Fixed
- torrentleech: PluginError only takes one string as an argument, it does not do string formatting.


## 2.14.19 (2018-08-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.18...2.14.19)
### Fixed
- imdb: fixed title parsing for long titles


## 2.14.18 (2018-08-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.17...2.14.18)
### Added
- Add option to allow empty links in html plugin ([#2098](https://github.com/Flexget/Flexget/issues/2098))


## 2.14.17 (2018-08-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.16...2.14.17)
### Fixed
- *  imdb_lookup: updated the scraper for the newish html structure


## 2.14.16 (2018-08-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.15...2.14.16)
### Fixed
- pytest crash if running tests without -q


## 2.14.15 (2018-08-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.14...2.14.15)
### Fixed
- trakt_list: fixed collection and watched not supporting episodes type when pushing to Trakt


## 2.14.14 (2018-08-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.13...2.14.14)
### Fixed
- qbittorrent: no longer crashes when path is empty, fixes [#2188](https://github.com/Flexget/Flexget/issues/2188)
- MyAnimeList: Use JSON instead of XML. Closes [#2183](https://github.com/Flexget/Flexget/issues/2183) ([#2152](https://github.com/Flexget/Flexget/issues/2152))



## 2.14.13 (2018-08-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.12...2.14.13)
### Fixed
- sabnzbd: Handle local nzb files correctly ([#2187](https://github.com/Flexget/Flexget/issues/2187))


## 2.14.12 (2018-07-31)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.11...2.14.12)
### Added
- slack: Support message attachments ([#2184](https://github.com/Flexget/Flexget/issues/2184))


## 2.14.11 (2018-07-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.10...2.14.11)
### Fixed
- series CLI - Could not remove dated episodes. Closes [#2179](https://github.com/Flexget/Flexget/issues/2179) ([#2182](https://github.com/Flexget/Flexget/issues/2182))


## 2.14.10 (2018-07-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.9...2.14.10)
### Fixed
- fuzer changed format a bit


## 2.14.9 (2018-07-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.8...2.14.9)
### Fixed
- guessit: better handling of weird titles, fixes [#2176](https://github.com/Flexget/Flexget/issues/2176)


## 2.14.8 (2018-07-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.7...2.14.8)

## 2.14.7 (2018-07-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.6...2.14.7)
### Added
- btn: added Origin as a config option

### Fixed
- passthepopcorn: if a 429 code is returned, the cookie must be deleted to avoid being locked out again
- passthepopcorn: nuke old cookies with wrong expiration dates


## 2.14.6 (2018-07-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.5...2.14.6)
### Changed
- rtorrent: no longer fails an entry when it cannot verify the torrent has been added ([#2174](https://github.com/Flexget/Flexget/issues/2174))

### Added
- btn: added `btn_origin` field eg. P2P, Internal, Scene


## 2.14.5 (2018-07-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.4...2.14.5)
### Fixed
- npo_watchlist: NPO Updated their website on July 12th and added capitalization to the parameters
- trakt_list: fixed the endpoints for special lists (collection etc.) -- thanks to @kasperj, fixes [#2165](https://github.com/Flexget/Flexget/issues/2165) [#2167](https://github.com/Flexget/Flexget/issues/2167)

### Changed
- qbittorrent: allow jinja replacement in path (config and entry), closes [#2113](https://github.com/Flexget/Flexget/issues/2113)


## 2.14.4 (2018-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.3...2.14.4)
### Changed
- npo_watchlist: increased domain delay to 8 seconds and no longer raises plugin errors on failure

### Fixed
- newznab: no longer crashes when trying to catch RequestException


## 2.14.3 (2018-07-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.2...2.14.3)
### Fixed
- horriblesubs: updated to work with new site layout, fixes [#2166](https://github.com/Flexget/Flexget/issues/2166) ([#2169](https://github.com/Flexget/Flexget/issues/2169))


## 2.14.2 (2018-06-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.1...2.14.2)
### Fixed
- trakt_lookup: unknown media type will simply not perform user data lookup, fixes [#2159](https://github.com/Flexget/Flexget/issues/2159)
- trakt: return an empty list instead of None to avoid None-checks, fixes [#2161](https://github.com/Flexget/Flexget/issues/2161)


## 2.14.1 (2018-06-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.14.0...2.14.1)

## 2.14.0 (2018-06-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.24...2.14.0)
### Changed
- trakt: all trakt plugins have been refactored, but functionality remains the same
- torrentleech: updated categories to match the new ones on the site
- iptorrents: categories have changed
- irc: task_re has been altered to allow more complex conditionals

### Fixed
- Fuzer fix ([#2158](https://github.com/Flexget/Flexget/issues/2158))


## 2.13.24 (2018-06-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.23...2.13.24)
### Fixed
- imdb_list: only fetch the hidden form value if logged in
- imdb_list: Fixed a problem with expired cookies not being reset properly, fixes [#2156](https://github.com/Flexget/Flexget/issues/2156)


## 2.13.23 (2018-06-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.22...2.13.23)
### Fixed
- imdb: Added `min_meta_score` to the config schema


## 2.13.22 (2018-06-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.21...2.13.22)
### Changed
- npo_watchlist: overhauled the plugin to match the new url and layout


## 2.13.21 (2018-05-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.20...2.13.21)
### Added
- imdb: Add metacritic score lookup functionality


## 2.13.20 (2018-05-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.19...2.13.20)
### Fixed
- thetvdb_list: added api_key requirement to comply with the new API


## 2.13.19 (2018-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.18...2.13.19)

## 2.13.18 (2018-05-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.17...2.13.18)
### Added
- quality: Added p60 (fps)


## 2.13.17 (2018-05-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.16...2.13.17)
### Fixed
- passthepopcorn: force cookie expiration after 30 days
- torrent_match: entries with non-existing `location` will properly be ignored


## 2.13.16 (2018-05-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.15...2.13.16)
### Added
- add base_path support to sonarr_list plugin ([#2134](https://github.com/Flexget/Flexget/issues/2134))


## 2.13.15 (2018-05-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.14...2.13.15)
### Fixed
- imdb_list: changed all urls to https as they enforce it on a lot of them, fixes [#2129](https://github.com/Flexget/Flexget/issues/2129)


## 2.13.14 (2018-04-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.13...2.13.14)

## 2.13.13 (2018-04-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.12...2.13.13)

## 2.13.12 (2018-04-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.11...2.13.12)

## 2.13.11 (2018-04-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.10...2.13.11)
### Changed
- torrentleech: updated to the new v5 interface


## 2.13.10 (2018-04-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.9...2.13.10)
### Fixed
- rss plugin all_entries option broken on python 3.3+
- *  imdb_list: adding/removal broke due to ajax url having changed. Plugin now uses same endpoints as the site
- imdb_list: some fields are optional and would therefore cause a crash if not present


## 2.13.9 (2018-04-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.8...2.13.9)
### Fixed
- Make sqlalchemy 1.1 and 1.2 behave the same. fix [#2058](https://github.com/Flexget/Flexget/issues/2058)


## 2.13.8 (2018-04-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.7...2.13.8)
### Changed
- The torrentleech output plugin is temporarily using the V4 api ([#2117](https://github.com/Flexget/Flexget/issues/2117))


## 2.13.7 (2018-04-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.6...2.13.7)
### Changed
- torrentleech: use task requests session to allow the use of cfscraper and domain limiters


## 2.13.6 (2018-03-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.5...2.13.6)

## 2.13.5 (2018-03-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.4...2.13.5)
### Fixed
- guessit parser: now properly handles strings and lists in quality components, fixes [#2100](https://github.com/Flexget/Flexget/issues/2100)


## 2.13.4 (2018-03-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.3...2.13.4)
### Changed
- newpct: plugin has been renamed to descargas2020 due to major site changes

### Added
- Pending list API - Added filter by entry title ([#2087](https://github.com/Flexget/Flexget/issues/2087))


## 2.13.3 (2018-03-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.2...2.13.3)
### Fixed
- imdb_list: fixed csv indexing by using DictReader, fixes [#2095](https://github.com/Flexget/Flexget/issues/2095) ([#2096](https://github.com/Flexget/Flexget/issues/2096))


## 2.13.2 (2018-03-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.1...2.13.2)
### Fixed
- series: fixed Too Many Variables crash on some OSs, fixes [#2091](https://github.com/Flexget/Flexget/issues/2091)


## 2.13.1 (2018-03-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.13.0...2.13.1)
### Changed
- all_series: no longer sets identified_by to 'ep'

### Fixed
- metainfo_series: use  identified_by  value passed from all_series etc., fixes [#2090](https://github.com/Flexget/Flexget/issues/2090)


## 2.13.0 (2018-03-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.11...2.13.0)
### Changed
- parsing: the parsers have been greatly simplified. Behaviour of internal parser is unchanged. Guessit 2.1.4+ now supported.


## 2.12.11 (2018-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.10...2.12.11)
### Fixed
- aria2: fixed crash when connection fails due to socket error
- *  Update cache control in API to better handle dynamic content in the browser. Cache-control: 0 means the brwoser will check if the etag is different, if so, download new copy else use browser cache.

### Changed
- Tasks api disabled tasks ([#2085](https://github.com/Flexget/Flexget/issues/2085)). Closes [#2084](https://github.com/Flexget/Flexget/issues/2084)

### Removed
- t411: removed cli commands for t411 as the site is dead


## 2.12.10 (2018-02-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.9...2.12.10)
### Added
- piratebay: Added option to specify url eg. alternative proxies in case of ISP blocking


## 2.12.9 (2018-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.8...2.12.9)
### Fixed
- update timeframe plugin to only work on accepted entries to reduce log noise and database hits.


## 2.12.8 (2018-02-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.7...2.12.8)
### Added
- Crash logs API ([#2079](https://github.com/Flexget/Flexget/issues/2079))


## 2.12.7 (2018-02-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.6...2.12.7)
### Added
- *  Support for Jinja2 Templating in ftp_tmp_path.
- Add jinja2 templates to ftp_download and fix infinite loop bug. ([#2078](https://github.com/Flexget/Flexget/issues/2078))

### Fixed
- *   Prevent download loop to last indefinitely.


## 2.12.6 (2018-02-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.5...2.12.6)
### Added
- argenteam: added new entry field `argenteam_subtitle`, which contains the url of the subtitle


## 2.12.5 (2018-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.4...2.12.5)
### Added
- qbittorrent: new config option to specify ssl and ssl verification
- Add SSL options to qBittorrent plugin ([#2074](https://github.com/Flexget/Flexget/issues/2074))

### Fixed
- the internal bittorrent utility functions will now use `name.utf-8` and `path.utf-8` if present, fixes [#2024](https://github.com/Flexget/Flexget/issues/2024)


## 2.12.4 (2018-02-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.3...2.12.4)

## 2.12.3 (2018-02-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.2...2.12.3)
### Changed
- changed the phrasing of the log message being displayed when a phase is disabled, closes [#2075](https://github.com/Flexget/Flexget/issues/2075)


## 2.12.2 (2018-02-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.1...2.12.2)
### Fixed
- Series parsing bug. Close [#2057](https://github.com/Flexget/Flexget/issues/2057)


## 2.12.1 (2018-01-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.12.0...2.12.1)
### Added
- Argenteam: new search plugin


## 2.12.0 (2018-01-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.24...2.12.0)
### Removed
- torrent411
- torrentshack
- t411
- sceneaccess
- freshon
- extratorrent

### Fixed
- download: fixed handling of local files with unicode characters in Python 2, fixes [#1965](https://github.com/Flexget/Flexget/issues/1965)
- rtorrent: fix unicode handling in Python 2, fixes [#1692](https://github.com/Flexget/Flexget/issues/1692)

### Changed
- subliminal: single=yes will now search for subtitles even if other languages are on disk/embedded, fixes [#2016](https://github.com/Flexget/Flexget/issues/2016)
- subliminal: will reject entries rather than fail when it's unable to find all requested subtitles, closes [#1709](https://github.com/Flexget/Flexget/issues/1709)
- rss: no longer saves last location if the last entry has no title and no guid, closes [#1885](https://github.com/Flexget/Flexget/issues/1885)


## 2.11.24 (2018-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.23...2.11.24)
### Fixed
- imdb_watchlist: no longer crashes when list contains more than 999 items, fixes [#2059](https://github.com/Flexget/Flexget/issues/2059)
- qualities: parsing invalid quality now defaults to 'unknown' instead of raising TypeError, fixes [#2028](https://github.com/Flexget/Flexget/issues/2028)

### Changed
- trakt_list: now displays a proper error message when list is 'watched' and type is 'episodes', related [#2056](https://github.com/Flexget/Flexget/issues/2056)


## 2.11.23 (2018-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.22...2.11.23)

## 2.11.22 (2018-01-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.21...2.11.22)

## 2.11.22 (2018-01-05)
### Added
- Add generic upgrade plugin
- Add generic timeframe plugin
- Add best_quality plugin
- ([#2036](https://github.com/Flexget/Flexget/pull/2036))


## 2.11.21 (2018-01-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.20...2.11.21)
### Added
- Add filmweb_watchlist input plugin ([#2034](https://github.com/Flexget/Flexget/issues/2034))


## 2.11.20 (2018-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.19...2.11.20)
### Fixed
- *  More web changes Newpct1
- More web changes Newpct1 ([#2054](https://github.com/Flexget/Flexget/issues/2054))


## 2.11.19 (2018-01-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.18...2.11.19)
### Added
- IFTTT notifications ([#2053](https://github.com/Flexget/Flexget/issues/2053))


## 2.11.18 (2017-12-31)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.17...2.11.18)
### Fixed
- imdb_watchlist plugin ([#2050](https://github.com/Flexget/Flexget/issues/2050)). Closes [#2035](https://github.com/Flexget/Flexget/issues/2035)


## 2.11.17 (2017-12-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.16...2.11.17)
### Changed
- torrent_match: added some debug logging


## 2.11.16 (2017-12-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.15...2.11.16)
### Fixed
- newpct1 urlrewriter ([#2048](https://github.com/Flexget/Flexget/issues/2048))


## 2.11.15 (2017-12-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.14...2.11.15)
### Fixed
- *  sonarr_list - Sonarr list now correctly load all entries, ignoring filters, when relevant. Also refactor. Closes [#2041](https://github.com/Flexget/Flexget/issues/2041)


## 2.11.14 (2017-12-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.12...2.11.14)
### Changed
- sonarr_list -Changes how root_folder_path option is setup ([#2046](https://github.com/Flexget/Flexget/issues/2046))
- symlink: Hardlinking folders to a path that does not exist will now create all necessary folders, extension of [#2044](https://github.com/Flexget/Flexget/issues/2044)

### Added
- sonarr_list - More options


## 2.11.12 (2017-12-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.11...2.11.12)
### Changed
- symlink - Create directories recursively for hardlinks ([#2044](https://github.com/Flexget/Flexget/issues/2044))


## 2.11.11 (2017-12-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.10...2.11.11)
### Fixed
- utorrent - web ui path names in config are case sensitive. Related [#2038](https://github.com/Flexget/Flexget/issues/2038)


## 2.11.10 (2017-12-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.9...2.11.10)

## 2.11.9 (2017-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.8...2.11.9)

## 2.11.8 (2017-12-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.7...2.11.8)
### Added
- proxy - Added `socks5h`


## 2.11.7 (2017-12-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.6...2.11.7)
### Added
- btn: new config option "append_quality"


## 2.11.6 (2017-11-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.5...2.11.6)

## 2.11.5 (2017-11-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.4...2.11.5)
### Fixed
- tmdb_lookup - Language lookup will return translated fields as well. Closed [#2021](https://github.com/Flexget/Flexget/issues/2021)


## 2.11.4 (2017-11-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.3...2.11.4)
### Fixed
- entry_list - quality field was not cached


## 2.11.3 (2017-11-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.2...2.11.3)
### Fixed
- crossmatch: no longer crashes when exact: no for int fields (and other non-iterable types)
- decompress - correctly pass exception to logger. Closes [#1953](https://github.com/Flexget/Flexget/issues/1953)
- status CLI - fix weird issue that task didnt have execution time. Closes [#2022](https://github.com/Flexget/Flexget/issues/2022)

### Changed
- crossmatch: inexact matching is now bi-directional
- Input generation in crossmatch, discover, torrent_match has been moved to a shared util


## 2.11.2 (2017-11-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.1...2.11.2)

## 2.11.1 (2017-11-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.11.0...2.11.1)
### Added
- Plugins for Gazelle-based sites (including RED and NWCD) ([#2017](https://github.com/Flexget/Flexget/issues/2017))


## 2.11.0 (2017-11-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.111...2.11.0)
### Added
- Python 3.6 compatibility ([#1632](https://github.com/Flexget/Flexget/issues/1632))
- torrent_match: plugin that matches .torrent contents with local files

### Fixed
- *  db vacuum - Moved vacuum to its own hook. Fixes  [#1596](https://github.com/Flexget/Flexget/issues/1596)


## 2.10.111 (2017-11-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.110...2.10.111)
### Added
- Added ability to lookup with language in TMDB ([#2015](https://github.com/Flexget/Flexget/issues/2015))


## 2.10.110 (2017-11-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.109...2.10.110)
### Added
- rtorrent: added fast_resume option that skips hash checking. Only works when the files are accessible from the Flexget host.

### Fixed
- sonarr_list: Fixed crash when matching failed. Closed [#1963](https://github.com/Flexget/Flexget/issues/1963)


## 2.10.109 (2017-11-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.108...2.10.109)

## 2.10.108 (2017-11-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.107...2.10.108)

## 2.10.107 (2017-11-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.106...2.10.107)
### Fixed
- newpct: urlrewriter now uses the new web format


## 2.10.106 (2017-11-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.105...2.10.106)
### Added
- Microsoft team notifier added ([#2004](https://github.com/Flexget/Flexget/issues/2004))


## 2.10.105 (2017-11-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.104...2.10.105)
### Fixed
- fix crash when an episode pack was picked up on a next_series_episodes task as latest


## 2.10.104 (2017-10-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.103...2.10.104)
### Fixed
- fix crash when no series aliases are present. closes [#1971](https://github.com/Flexget/Flexget/issues/1971)


## 2.10.103 (2017-10-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.102...2.10.103)
### Fixed
- bluray estimator: properly handle empty results, fixes [#1973](https://github.com/Flexget/Flexget/issues/1973)


## 2.10.102 (2017-10-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.101...2.10.102)
### Changed
- Switch TPB TLD to .org ([#1989](https://github.com/Flexget/Flexget/issues/1989))


## 2.10.101 (2017-10-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.100...2.10.101)
### Added

- Added WordPress Authentication Plugin ([#1954](https://github.com/Flexget/Flexget/issues/1954))


## 2.10.100 (2017-10-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.99...2.10.100)
### Added
- Series api - season packs ([#1988](https://github.com/Flexget/Flexget/issues/1988))
- React Web UI ([#1854](https://github.com/Flexget/Flexget/issues/1854))


## 2.10.99 (2017-10-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.98...2.10.99)
### Fixed
- series parser: will now attempt to parse as an episode before trying as a season pack, fixes [#1986](https://github.com/Flexget/Flexget/issues/1986)
- convert_magnet: add check for libtorrent version 1.1.3+, fixes [#1983](https://github.com/Flexget/Flexget/issues/1983)


## 2.10.98 (2017-10-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.97...2.10.98)
### Fixed
- passthepopcorn: fixed movie year comparison by converting to int, fixes [#1982](https://github.com/Flexget/Flexget/issues/1982)


## 2.10.97 (2017-10-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.96...2.10.97)
### Fixed
- irc: fixed a bug with cli commands introduced in the last commit


## 2.10.96 (2017-10-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.95...2.10.96)
### Fixed
- irc: potential fix for IOError 24 too many open files. Now also requires irc_bot 1.0.32+.


## 2.10.95 (2017-09-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.94...2.10.95)
### Fixed
- fixed duplicates missing field and added tests. closed [#1972](https://github.com/Flexget/Flexget/issues/1972)


## 2.10.94 (2017-09-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.93...2.10.94)
### Added
- Additional options for adding Sonarr series ([#1969](https://github.com/Flexget/Flexget/issues/1969))


## 2.10.93 (2017-09-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.92...2.10.93)
### Added

- Added [pending_list](/Plugins/List/pending_list) plugin

## 2.10.92 (2017-09-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.91...2.10.92)
### Fixed
- ptn: Ptn search plugin gets results again.


## 2.10.91 (2017-09-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.90...2.10.91)
### Added
- Add autofrom Option to Email Notify Plugin ([#1966](https://github.com/Flexget/Flexget/issues/1966))

### Fixed
- newpct: hopefully made the link search more robust, fixes [#1964](https://github.com/Flexget/Flexget/issues/1964)

### Changed
- awesomehd: changed schema to allow specifying passkey directly


## 2.10.90 (2017-09-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.89...2.10.90)
### Fixed
- passthepopcorn: no longer set freetorrent to 0 by default as it causes issues


## 2.10.89 (2017-09-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.88...2.10.89)

## 2.10.88 (2017-09-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.87...2.10.88)
### Added
- added passthepopcorn plugin
- added a search plugin for AHD

### Fixed
- Fix series_premiere + series pairing. Fixes [#1960](https://github.com/Flexget/Flexget/issues/1960) ([#1961](https://github.com/Flexget/Flexget/issues/1961))


## 2.10.87 (2017-09-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.86...2.10.87)
### Added
- quality: Added VP9 quality


## 2.10.86 (2017-09-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.85...2.10.86)
### Fixed
- nfo_lookup: no longer returns after finding one NFO


## 2.10.85 (2017-09-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.84...2.10.85)
### Fixed
- pogcal: fixed login check
- pogcal: switched to https, which seems to be required for login now, fixes [#1958](https://github.com/Flexget/Flexget/issues/1958)


## 2.10.84 (2017-09-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.83...2.10.84)

## 2.10.83 (2017-08-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.82...2.10.83)
### Fixed
- nzb_size: no longer crashes if filename field is None, closes [#1948](https://github.com/Flexget/Flexget/issues/1948)


## 2.10.82 (2017-08-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.81...2.10.82)

## 2.10.81 (2017-08-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.80...2.10.81)
### Fixed
- Fix missing grid-favourite bug in npo_watchlist ([#1942](https://github.com/Flexget/Flexget/issues/1942))


## 2.10.80 (2017-08-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.79...2.10.80)

## 2.10.79 (2017-08-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.78...2.10.79)

## 2.10.78 (2017-08-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.77...2.10.78)
### Fixed
- *updated PR* npo_watchlist: Rewrite to support new npo.nl layout ([#1907](https://github.com/Flexget/Flexget/issues/1907))


## 2.10.77 (2017-08-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.76...2.10.77)

## 2.10.76 (2017-08-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.75...2.10.76)
### Fixed
- series premiere - Fix issue that series premiere accepted all series on rerun. Fix [#1906](https://github.com/Flexget/Flexget/issues/1906)


## 2.10.75 (2017-08-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.74...2.10.75)
### Fixed
- fixed bug in rlsbb.py that occurred when the entry had no urls field ([#1904](https://github.com/Flexget/Flexget/issues/1904))
- fixed bug in rmz.py that caused an error if the entry does not contain an urls field ([#1905](https://github.com/Flexget/Flexget/issues/1905))

### Added
- added urlrewrite plugin for allyoulike.com ([#1903](https://github.com/Flexget/Flexget/issues/1903))


## 2.10.74 (2017-07-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.73...2.10.74)
### Fixed
- series - Specials that look like season packs were rejected. Fixes [#1900](https://github.com/Flexget/Flexget/issues/1900)


## 2.10.73 (2017-07-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.72...2.10.73)
### Added
- symlink: Added support for hardlinking files and dirs ([#1898](https://github.com/Flexget/Flexget/issues/1898))
- New plugin: abort_if_exists ([#1899](https://github.com/Flexget/Flexget/issues/1899))


## 2.10.72 (2017-07-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.71...2.10.72)

## 2.10.71 (2017-07-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.70...2.10.71)
### Fixed
- series - Tighten season pack custom schema


## 2.10.70 (2017-07-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.69...2.10.70)

## 2.10.69 (2017-07-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.68...2.10.69)
### Fixed
- Update sonarr_list.py ([#1895](https://github.com/Flexget/Flexget/issues/1895))
- torrent_alive - Fail gracefully if torrent does not have tracker specified. Closes [#1891](https://github.com/Flexget/Flexget/issues/1891)


## 2.10.68 (2017-07-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.67...2.10.68)
### Fixed
- retry_failed - Set hard limit for max failures. Closes [#1852](https://github.com/Flexget/Flexget/issues/1852)


## 2.10.67 (2017-07-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.66...2.10.67)
### Changed
- *  api - /logout, /server/reload, /server/shutdown, /database/vacuum, /database/cleanup, and /database/reset_plugin use POST instead of GET
- api - Updated unsafe requests to use POST instead of GET ([#1861](https://github.com/Flexget/Flexget/issues/1861))

### Fixed
- irc: Print skipped line when skipping ([#1890](https://github.com/Flexget/Flexget/issues/1890))
- irc: Made sure ignores actually work ([#1889](https://github.com/Flexget/Flexget/issues/1889))


## 2.10.66 (2017-06-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.65...2.10.66)
### Added
- Add a threshold setting next_series_seasons

### Fixed
- updated the nyaa plugin to use the new url. ([#1887](https://github.com/Flexget/Flexget/issues/1887))


## 2.10.65 (2017-06-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.64...2.10.65)
### Added
- Added urlrewrite plugin for Rlsbb ([#1884](https://github.com/Flexget/Flexget/issues/1884))


## 2.10.64 (2017-06-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.63...2.10.64)
### Fixed
- rmz urlrewriter: fixed bug that loses links if another plugin adds links to the urls field of an entry before the urlrewriter is executed ([#1886](https://github.com/Flexget/Flexget/issues/1886))


## 2.10.63 (2017-06-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.62...2.10.63)
### Added
- urlrewrite plugin for rmz.cr (rapidmoviez.com|rapidmoviez.eu) ([#1879](https://github.com/Flexget/Flexget/issues/1879))


## 2.10.62 (2017-06-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.61...2.10.62)
### Fixed
- rss - Made rss plugin look for task.requests.headers. Also removed calls to basestring. Fixes [#1876](https://github.com/Flexget/Flexget/issues/1876)
- split_title util crash when got a title that looked like a year. Fixes [#1877](https://github.com/Flexget/Flexget/issues/1877)


## 2.10.61 (2017-06-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.60...2.10.61)
### Fixed
- email - Catch timeout from server exception. Closed [#1873](https://github.com/Flexget/Flexget/issues/1873)


## 2.10.60 (2017-06-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.59...2.10.60)
### Added
- parser - Support for DD+ audio and more channels ([#1842](https://github.com/Flexget/Flexget/issues/1842))

### Fixed
- trakt_lookup: no longer crashes when an actor occurs multiple times in the json response, fixes [#1839](https://github.com/Flexget/Flexget/issues/1839)
- trakt_lookup: properly handle season lookup failures
- serienjunkies: fixed crash when serienjunkies urlrewriter was used without the plugin, fixes [#1868](https://github.com/Flexget/Flexget/issues/1868)


## 2.10.59 (2017-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.58...2.10.59)
### Fixed
- make pathlib requirement needed only when version is lower than 3.4. Closes [#1822](https://github.com/Flexget/Flexget/issues/1822)


## 2.10.58 (2017-06-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.56...2.10.58)
### Added
- bittorrent - expose torrent name in Torrent class ([#1862](https://github.com/Flexget/Flexget/issues/1862))
- series CLI:
    - use environment variables for defaults ([#1850](https://github.com/Flexget/Flexget/issues/1850))
    - manually add entities to series database ([#1856](https://github.com/Flexget/Flexget/issues/1856))
- series begin ([#1841](https://github.com/Flexget/Flexget/issues/1841)):
    - season (e.g. S02) accepted as ID, converted to SXXE01 internally
    - CLI --forget option 
- logger - use environment variables for rotating log parameters ([#1857](https://github.com/Flexget/Flexget/issues/1857))

### Changed
- deluge - render label ([#1840](https://github.com/Flexget/Flexget/issues/1840))


## 2.10.56 (2017-05-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.55...2.10.56)
### Fixed
- python3 compatibility for magnet base32 btih
- Add support for base32 encoded magnet btih


## 2.10.55 (2017-05-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.54...2.10.55)
### Fixed
- newpct - Detect correct IDs ([#1838](https://github.com/Flexget/Flexget/issues/1838))
- locked requests version to ~=2.16.1 ([#1846](https://github.com/Flexget/Flexget/issues/1846))


## 2.10.54 (2017-05-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.53...2.10.54)
### Added
- series CLI - --sort-by argument for series show ([#1836](https://github.com/Flexget/Flexget/issues/1836))
- trakt_calendar - new plugin for pulling all or personal calendar from trakt.tv ([#1824](https://github.com/Flexget/Flexget/issues/1824))


## 2.10.53 (2017-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.52...2.10.53)
### Fixed
- iptorrents - now properly handles when no results are found


## 2.10.52 (2017-05-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.51...2.10.52)
### Fixed
- rtorrent - use socket.sendall to ensure all data is sent ([#1818](https://github.com/Flexget/Flexget/issues/1818))
- subtitle_list - logging error

### Changed
- series CLI - Hide unseen episodes ([#1835](https://github.com/Flexget/Flexget/issues/1835))


## 2.10.51 (2017-05-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.50...2.10.51)
### Fixed
- torrent - better exception handling of malformed torrents ([#1821](https://github.com/Flexget/Flexget/issues/1821))
- series CLI - series show now return shows in the correct order (ascending)


## 2.10.50 (2017-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.49...2.10.50)
### Fixed
- series - rare issue when episode does not have an identified_by field ([#1833](https://github.com/Flexget/Flexget/issues/1833))


## 2.10.49 (2017-05-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.48...2.10.49)
### Fixed
- blu-ray.com: search params changed, updated accordingly ([#1832](https://github.com/Flexget/Flexget/issues/1832))

### Added
- sort_by - Option to ignore leading articles ([#1831](https://github.com/Flexget/Flexget/issues/1831))


## 2.10.48 (2017-05-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.47...2.10.48)
### Fixed
- next_series_seasons - Limit size of emit in one run ([#1828](https://github.com/Flexget/Flexget/issues/1828))
- next_series_seasons - Use latest download for rerun entry generation ([#1829](https://github.com/Flexget/Flexget/issues/1829))


## 2.10.47 (2017-05-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.46...2.10.47)
### Fixed
- series - Grammar, spellcheck for logging


## 2.10.46 (2017-05-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.45...2.10.46)
### Fixed
- notify/Notifiers - In-file documentation brought up-to-date

## 2.10.45 (2017-05-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.44...2.10.45)
### Fixed
- next_series_seasons - Resolve issue preventing rerun

## 2.10.44 (2017-05-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.43...2.10.44)
### Changed
- next_series_seasons:
    - Recognize "Season XX" as season pack
    - Ensure that 4-digit seasons are recognized as such and not SSEE
strings

## 2.10.43 (2017-05-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.42...2.10.43)
### Fixed
- include - correctly reloads and triggers config change when needed ([#1733](https://github.com/Flexget/Flexget/issues/1733))


## 2.10.42 (2017-05-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.41...2.10.42)
### Fixed
- IPTorrents - fix plugin due to new layout ( [#1812](https://github.com/Flexget/Flexget/issues/1812))


## 2.10.41 (2017-05-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.40...2.10.41)
### Fixed
- Change t411 domain name change from .ai to .al ([#1811](https://github.com/Flexget/Flexget/issues/1811))
- `next_series_episodes`/`next_series_seasons` emitted the begin episode in error if there was a gap in series history
- CLI `series show` sort bug
- `next_series_episodes`/`next_series_seasons` didn't emit the next entity if the last one was a season pack without series begin set
- log message now appears if you to try lookup season packs with `thetvdb_lookup`, which doesn't support them

### Added
- Season packs phase 2 ([#1797](https://github.com/Flexget/Flexget/issues/1797)):
    - season pack support to CLI `series forget`
    - forget multiple entities per `series forget` command
    - Trakt season pack lookup


## 2.10.40 (2017-04-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.39...2.10.40)
### Added
- download_auth - enable generic basic and digest auth ([#1806](https://github.com/Flexget/Flexget/issues/1806))


## 2.10.39 (2017-04-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.38...2.10.39)
### Changed
- irc - changed logging level to DEBUG when entry doesn't match task regexp


## 2.10.38 (2017-04-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.37...2.10.38)
### Added
- trakt_lookup - season pack support ([#1805](https://github.com/Flexget/Flexget/issues/1805))


## 2.10.37 (2017-04-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.36...2.10.37)

## 2.10.36 (2017-04-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.35...2.10.36)
### Fixed
- couchpotato_list - minor fix in debug logging ([#1803](https://github.com/Flexget/Flexget/issues/1803))


## 2.10.35 (2017-04-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.34...2.10.35)

## 2.10.34 (2017-04-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.33...2.10.34)
### Fixed
- next_series_episodes - scenario where latest entity is an un-downloaded season pack ([#1799](https://github.com/Flexget/Flexget/issues/1799))

### Added
- crossmatch - all_fields option (default False), which requires all fields between entries to match ([#1792](https://github.com/Flexget/Flexget/issues/1792))


## 2.10.33 (2017-04-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.32...2.10.33)
### Fixed
- telegram - update being a channel_post ([#1795](https://github.com/Flexget/Flexget/issues/1795))
- api - respond correctly to preflight browser CORS checks ([#1784](https://github.com/Flexget/Flegxet/issues/1784))

### Added
- series - support for advanced season pack config. ([#1791](https://github.com/Flexget/Flexget/issues/1791))
- deluge - Rename top-level torrent folder ([#1790](https://github.com/Flexget/Flexget/issues/1790))
- series - expose `identified_by` and `exact` in entry ([#1796](https://github.com/Flexget/Flexget/issues/1796))


## 2.10.32 (2017-04-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.31...2.10.32)
### Added
- if - `utcnow` variable available in expressions ([#1793](https://github.com/Flexget/Flexget/issues/1793))


## 2.10.31 (2017-04-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.30...2.10.31)
### Added
- api - `Access-Control-Expose-Headers` is now sent in CORS responses to mark custom headers as safe for JavaScript ([#1786](https://github.com/Flexget/Flexget/issues/1786))

## 2.10.30 (2017-04-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.29...2.10.30)
### Fixed
- torrent411 - force download in HTTPS and domain name fix ([#1777](https://github.com/Flexget/Flexget/issues/1777))
- series - make sure it doesn't crash trying to merge `season_packs` settings ([#1774](https://github.com/Flexget/Flexget/issues/1774))


## 2.10.29 (2017-04-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.28...2.10.29)
### Fixed
- next_series_episodes - correctly look for next season when all previous downloads are season packs ([#1776](https://github.com/Flexget/Flexget/issues/1776))
- next_series_seasons - check following season if latest season is completed
- series_premiere - added support to validate against season packs ([#1775](https://github.com/Flexget/Flexget/issues/1775))
- trakt plugins - use HTTPS and correct URLs ([#1760](https://github.com/Flexget/Flexget/issues/1760))

### Added
- btn - search by season when the entry is a season pack ([#1778](https://github.com/Flexget/Flexget/issues/1778))


## 2.10.28 (2017-04-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.27...2.10.28)
### Fixed
- alpharatio - added check for invalid cookie, fix crash on no results found


## 2.10.27 (2017-04-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.26...2.10.27)
### Fixed
- alpharatio: no longer relies on the ordering of table columns ([#1690](https://github.com/Flexget/Flexget/issues/1690))
- trakt_list - crash on missing key ([#1745](https://github.com/Flexget/Flexget/issues/1745))
- telegram - handled edited messages in bot updates ([#1768](https://github.com/Flexget/Flexget/issues/1768))

### Changed
- irc - "Injecting..." log message has been changed to debug level


## 2.10.26 (2017-04-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.25...2.10.26)
### Added
- series - [season pack](/Plugins/series/season_packs) support phase 1 ([#1710](https://github.com/Flexget/Flexget/issues/1761))

## 2.10.25 (2017-04-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.24...2.10.25)
### Fixed
- t411 - use HTTPS for accessing API ([#1763](https://github.com/Flexget/Flexget/issues/1761))

## 2.10.24 (2017-03-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.23...2.10.24)
### Fixed
- email - persistent connection between tasks and wrong config usage ([#1761](https://github.com/Flexget/Flexget/issues/1761))
- series - correct comparison for special episodes ([#1592](https://github.com/Flexget/Flexget/issues/1592))


## 2.10.23 (2017-03-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.22...2.10.23)
### Fixed
- rutracker - URL match based on regexp
- email - keep smtp server connection open between notifications ([#1751](https://github.com/Flexget/Flexget/issues/1751))
- t411 - official domain change from .li to .ai ([#1759](https://github.com/Flexget/Flexget/issues/1759))


## 2.10.22 (2017-03-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.21...2.10.22)
### Fixed
- move - no longer crashes on permission errors ([#1747](https://github.com/Flexget/Flexget/issues/1747))
- lostfilm - link changed on site ([#1753](https://github.com/Flexget/Flexget/issues/1753))


## 2.10.21 (2017-03-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.20...2.10.21)
### Fixed
- deluge - prepared for no files key when magnetizing ([#1752](https://github.com/Flexget/Flexget/issues/1752))

## 2.10.20 (2017-03-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.19...2.10.20)
### Fixed
- join - after API change, api_key is now mandatory ([#1746](https://github.com/Flexget/Flexget/issues/1746))


## 2.10.19 (2017-03-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.18...2.10.19)
### Changed
- series CLI - extend `series list` help message ([#1720](https://github.com/Flexget/Flexget/issues/1720) / [#1737](https://github.com/Flexget/Flexget/issues/1737))


## 2.10.18 (2017-03-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.17...2.10.18)
### Fixed
- npo_watchlist - use HTTPS ([#1738](https://github.com/Flexget/Flexget/issues/1738))

## 2.10.17 (2017-03-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.16...2.10.17)

- npo_watchlist - use `SessionRequests` to rate-limit ([#1739](https://github.com/Flexget/Flexget/issues/1739))

## 2.10.16 (2017-03-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.15...2.10.16)
### Added
- mirrors for rutracker plugin ([#1736](https://github.com/Flexget/Flexget/issues/1736))


## 2.10.15 (2017-03-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.14...2.10.15)
### Changed
- delete - call log.warning instead of raising PluginWarning ([#1723](https://github.com/Flexget/Flexget/issues/1723))
- tvmaze - use https ([#1724](https://github.com/Flexget/Flexget/issues/1724))

### Fixed
- clean_transmission - now does something
- tvmaze - strip `_id` suffix of query params ([#1724](https://github.com/Flexget/Flexget/issues/1724))


## 2.10.14 (2017-03-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.13...2.10.14)
### Fixed
- notify - issue when trying to notify both to `notify` and `task` scope ([#1726](https://github.com/Flexget/Flexget/issues/1726))


## 2.10.13 (2017-03-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.12...2.10.13)
### Fixed
- web-ui - UI building process  ([#1731](https://github.com/Flexget/Flexget/issues/1731))


## 2.10.12 (2017-03-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.11...2.10.12)
### Fixed
- morethantv - site endlessly redirects when cookie is invalid ([#1729](https://github.com/Flexget/Flexget/issues/1729))


## 2.10.11 (2017-03-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.10...2.10.11)
### Fixed
- next_trakt_episodes - report config error when 'list' option is not given


## 2.10.10 (2017-03-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.9...2.10.10)
### Fixed
- plex - Fixed schema defaults. Fixed [#1713](https://github.com/Flexget/Flexget/issues/1713)


## 2.10.9 (2017-02-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.8...2.10.9)
### Added
- Add Pushsafer Notification Service ([#1712](https://github.com/Flexget/Flexget/issues/1712))


## 2.10.8 (2017-02-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.7...2.10.8)
### Fixed
- filelist: now properly attemps to grab the full title of search results
- irc: fixed compatibility with py3 (urllib)


## 2.10.7 (2017-02-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.6...2.10.7)
### Fixed
- filelist: fixed cookie renewal


## 2.10.6 (2017-02-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.5...2.10.6)
### Fixed
- irc: optional fields now default to empty string instead of None


## 2.10.5 (2017-02-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.4...2.10.5)
### Fixed
- btn: updated to new domain, related [#1698](https://github.com/Flexget/Flexget/issues/1698)

### Changed
- rutracker - always use https ([#1703](https://github.com/Flexget/Flexget/issues/1703))


## 2.10.4 (2017-02-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.3...2.10.4)
### Added
- *  jinja2 filters CLI
- jinja2 filters CLI ([#1702](https://github.com/Flexget/Flexget/issues/1702))
- NewPCT added search feature ([#1680](https://github.com/Flexget/Flexget/issues/1680))

### Fixed
- catch db vacuum crash for now. Fixes [#1596](https://github.com/Flexget/Flexget/issues/1596)


## 2.10.3 (2017-02-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.2...2.10.3)
### Added
- Added Entry list search ability ([#1691](https://github.com/Flexget/Flexget/issues/1691))

### Fixed
- filelist: search_in now works
- filelist: fixed search_in config type
- fixed logic in default jinja statement. Fixes [#1701](https://github.com/Flexget/Flexget/issues/1701)

### Changed
- added ability to set a custom message for task notifications
- made jinja `re_search` filter case insensitive. Closed [#1689](https://github.com/Flexget/Flexget/issues/1689)


## 2.10.2 (2017-02-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.1...2.10.2)
### Fixed
- morethantv: fixed a crash when login request fails
- btn: no longer crashes if the api does not return a json object, closes [#1698](https://github.com/Flexget/Flexget/issues/1698)

### Added
- filelist: new search plugin for FileList
- unique: reject/accept duplicate entries


## 2.10.1 (2017-02-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.10.0...2.10.1)

## 2.10.0 (2017-02-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.23...2.10.0)
### Added
- Added ability to always send task scoped notifications ([#1662](https://github.com/Flexget/Flexget/issues/1662))
- *  My Anime List input plugin
- *  My Anime List input plugin ([#1629](https://github.com/Flexget/Flexget/issues/1629))
- * [UI] Config section allows editing of variables
- quality: added support for 2160p
- *  convert_magnet: new config option to fail entries if conversion fails, closes [#1619](https://github.com/Flexget/Flexget/issues/1619)
- *  subliminal: added support for .rar files
- slack - Added ability to override icon via image url

### Changed
- series parser: added support for Exx identifier
- * [UI] Username is autofilled on login page
- npo_watchlist: updated to only grab broadcasts; previously it also grabbed trailers
- piratebay: replacing single quotes with spaces as their search engine doesn't like them

### Fixed
- *  added ability to always send task scoped notification if when there's no accepted/failed entries. Closes [#1657](https://github.com/Flexget/Flexget/issues/1657)
- * [UI] Removing a show when in search mode, keeps the UI in search page [#1559](https://github.com/Flexget/Flexget/issues/1559)
- * [UI] improves version checking, fixes [#1617](https://github.com/Flexget/Flexget/issues/1617)
- *  sickbeard: fixed a typo that caused a crash when 'include_data: yes', fixes [#1623](https://github.com/Flexget/Flexget/issues/1623)
- *  est_released_movies: Fixed crash with movie_year of None ([#1602](https://github.com/Flexget/Flexget/issues/1602))


## 2.9.23 (2017-02-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.22...2.9.23)
### Added
- New lostfilm plugin ([#1681](https://github.com/Flexget/Flexget/issues/1681))


## 2.9.22 (2017-02-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.21...2.9.22)

## 2.9.21 (2017-02-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.20...2.9.21)
### Added
- freshon search plugin


## 2.9.20 (2017-02-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.19...2.9.20)
### Changed
- Update rutracker_auth plugin ([#1684](https://github.com/Flexget/Flexget/issues/1684))


## 2.9.19 (2017-02-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.18...2.9.19)
### Fixed
- divxatope: changed domain to divxatope1, fixes [#1601](https://github.com/Flexget/Flexget/issues/1601)
- divxatope to use new domain divxatope1 ([#1655](https://github.com/Flexget/Flexget/issues/1655))

### Added
- from_rtorrent: added `load_date` field (torrent added date)
- aria2: added filename option (known as --out parameter in aria2)

### Changed
- jinja: changed parsedate jinja filter to support more formats


## 2.9.18 (2017-02-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.17...2.9.18)
### Fixed
- proxies - Fixed socks5 support


## 2.9.17 (2017-02-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.16...2.9.17)
### Fixed
- check_subtitles: now properly finds internal subtitles
- sickbeard - Handle corrupt data from the API. Fixes [#1672](https://github.com/Flexget/Flexget/issues/1672)

### Added
- url schema format - Added sock5 as a valid protocol. Related [#992](https://github.com/Flexget/Flexget/issues/992)


## 2.9.16 (2017-02-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.15...2.9.16)

## 2.9.15 (2017-02-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.14...2.9.15)
### Fixed
- myepisodes, myepisodes_list: login check is no longer dependent on username
- rtorrent: fixed python 3 crash (UnboundLocalError) caused by try-except scope changes, fixes [#1669](https://github.com/Flexget/Flexget/issues/1669)


## 2.9.14 (2017-02-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.13...2.9.14)
### Fixed
- move/copy: 'along' files are now properly renamed when 'rename' contains an extension, but 'keep_extension: yes' is set


## 2.9.13 (2017-02-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.12...2.9.13)
### Fixed
- serienjunkies: added 'task' interface, which allows the plugin to be used in a task config
- download: no longer crashes when cleaning temp files that don't exist


## 2.9.12 (2017-02-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.11...2.9.12)
### Fixed
- rapidpush - Fixed message format. Closed [#1665](https://github.com/Flexget/Flexget/issues/1665)
- Update npo_watchlist ([#1664](https://github.com/Flexget/Flexget/issues/1664))


## 2.9.11 (2017-01-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.10...2.9.11)
### Changed
- kodi_library: default to port 8080


## 2.9.10 (2017-01-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.9...2.9.10)
### Fixed
- movie_list: fixed cli commands 'add' and 'del', which crashed under certain conditions, fixes [#1606](https://github.com/Flexget/Flexget/issues/1606)
- Fix crash when kodi_library encounters a network error. fix [#1653](https://github.com/Flexget/Flexget/issues/1653)
- slack - Fix setting icon_emoji. Fixes [#1649](https://github.com/Flexget/Flexget/issues/1649)


## 2.9.9 (2017-01-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.8...2.9.9)
### Fixed
- Stop loading all http responses into memory. fix [#1647](https://github.com/Flexget/Flexget/issues/1647)
- plugins cli - Changed `group` to `interface`. Fixes [#1650](https://github.com/Flexget/Flexget/issues/1650)
- iptorrents - Fix both crash issues mentioned in [#1643](https://github.com/Flexget/Flexget/issues/1643) ([#1651](https://github.com/Flexget/Flexget/issues/1651))


## 2.9.8 (2017-01-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.6...2.9.8)
### Added
- Add url rewrite support for bt.hliang.com ([#1630](https://github.com/Flexget/Flexget/issues/1630))
- imdb_watchlist: added support for choosing types ([#1645](https://github.com/Flexget/Flexget/issues/1645))
- *  toast - Added mac support

### Fixed
- T411 url has changed (still one) ([#1641](https://github.com/Flexget/Flexget/issues/1641))
- my_anime_list: coerce default status and type to lists in Python 3
- my_anime_list: added missing anime types, fixes [#1640](https://github.com/Flexget/Flexget/issues/1640)


## 2.9.6 (2017-01-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.5...2.9.6)
### Fixed
- Remove strictness in API trailing slashes, fixes [#1635](https://github.com/Flexget/Flexget/issues/1635)


## 2.9.5 (2017-01-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.4...2.9.5)
### Changed
- series parser: added support for Exx identifier

### Added
- *  My Anime List input plugin
- My Anime List input plugin ([#1629](https://github.com/Flexget/Flexget/issues/1629))


## 2.9.4 (2017-01-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.3...2.9.4)
### Added
- [UI] Config section allows editing of variables


## 2.9.3 (2017-01-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.2...2.9.3)
### Added
- quality: added support for 2160p

### Fixed
- [UI] Removing a show when in search mode, keeps the UI in search page [#1559](https://github.com/Flexget/Flexget/issues/1559)
- [UI] improves version checking, fixes [#1617](https://github.com/Flexget/Flexget/issues/1617)

### Changed
- [UI] Username is autofilled on login page


## 2.9.2 (2017-01-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.1...2.9.2)
### Fixed
- sickbeard: fixed a typo that caused a crash when 'include_data: yes', fixes [#1623](https://github.com/Flexget/Flexget/issues/1623)


## 2.9.1 (2017-01-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.9.0...2.9.1)
### Changed
- npo_watchlist: updated to only grab broadcasts; previously it also grabbed trailers
- piratebay: replacing single quotes with spaces as their search engine doesn't like them

### Added
- convert_magnet: new config option to fail entries if conversion fails, closes [#1619](https://github.com/Flexget/Flexget/issues/1619)
- subliminal: added support for .rar files

### Fixed
- est_released_movies: Fixed crash with movie_year of None ([#1602](https://github.com/Flexget/Flexget/issues/1602))


## 2.9.0 (2017-01-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.24...2.9.0)
### Changed
- The notification system has been overhauled again
- Rename 'secrets' plugin to 'variables', and change usage.
- Convert `if` plugin to use jinja2 expressions instead of raw python


## 2.8.24 (2017-01-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.20...2.8.24)
### Fixed
- bakabt - Update URLs ([#1614](https://github.com/Flexget/Flexget/issues/1614))
- rarbg: tokens are now fetched with the same domain delay as other requests, fixes [#1560](https://github.com/Flexget/Flexget/issues/1560)

### Added
- *  new search plugin for torrentday
- new search plugin for private tracker torrentday ([#1597](https://github.com/Flexget/Flexget/issues/1597))


## 2.8.20 (2017-01-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.19...2.8.20)
### Fixed
- aria2 options from config file were ignored when passing a torrent file rather than uri
- Prevent crash in aria2 plugin in certain configurations. fix [#1604](https://github.com/Flexget/Flexget/issues/1604)
- convert_magnet on python 3
- convert_magnet plugin compatibility for libtorrent version <= 0.16.13.0 fix [#1514](https://github.com/Flexget/Flexget/issues/1514)
- npo_watchlist: properly strip/convert invalid Windows characters

### Changed
- Plex improvements ([#1607](https://github.com/Flexget/Flexget/issues/1607))


## 2.8.19 (2017-01-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.18...2.8.19)
### Changed
- trakt_list now populates trakt series/movie name and year fields


## 2.8.18 (2017-01-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.17...2.8.18)
### Fixed
- torrentleech - Fix torrentleech URLs after changes on the site


## 2.8.17 (2017-01-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.16...2.8.17)
### Fixed
- terminal - Strip spaces before new lines in porcelain style table. Fixes [#1584](https://github.com/Flexget/Flexget/issues/1584)


## 2.8.16 (2017-01-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.15...2.8.16)
### Added
- input plugin for kitsu.io


## 2.8.15 (2017-01-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.14...2.8.15)
### Fixed
- nyaa changed TLD from .eu to .se
- bakabt changed TLDs from .com to .me
- nyaa changed TLD


## 2.8.14 (2016-12-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.13...2.8.14)
### Fixed
- npo_watchlist: words in dates are now properly parsed, fixes [#1588](https://github.com/Flexget/Flexget/issues/1588)


## 2.8.13 (2016-12-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.12...2.8.13)

## 2.8.12 (2016-12-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.11...2.8.12)
### Fixed
- movie list CLI - Fixed crash. Fixed [#1585](https://github.com/Flexget/Flexget/issues/1585)


## 2.8.11 (2016-12-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.10...2.8.11)
### Fixed
- Logger does not attempt to print characters unsupported by current terminal. fix [#1558](https://github.com/Flexget/Flexget/issues/1558)


## 2.8.10 (2016-12-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.9...2.8.10)
### Fixed
- Errors with some colorized non-ascii text being sent from daemon on py27 fix [#1553](https://github.com/Flexget/Flexget/issues/1553)
- email - Use `text_to_native_str` to avoid crash on some auth types. Fixes [#1569](https://github.com/Flexget/Flexget/issues/1569)


## 2.8.9 (2016-12-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.8...2.8.9)
### Fixed
- failed CLI - Added another column to be wrapped. Fixes [#1580](https://github.com/Flexget/Flexget/issues/1580)


## 2.8.8 (2016-12-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.7...2.8.8)
### Added
- New sort_by_weight plugin

### Fixed
- imdb: updated language parsing to search for 'primary_language'


## 2.8.7 (2016-12-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.6...2.8.7)
### Added
- movie-list CLI - Added ability to delete movie by ID

### Fixed
- Form plugin not working on pages including non-ascii data. fix [#1576](https://github.com/Flexget/Flexget/issues/1576)


## 2.8.6 (2016-12-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.5...2.8.6)
### Fixed
- T411: Update domain url to .li, fixes [#1567](https://github.com/Flexget/Flexget/issues/1567)

### Changed
- trakt_lookup: removed images as Trakt.tv no longer provides them


## 2.8.5 (2016-12-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.4...2.8.5)
### Fixed
- Updated horriblesubs to use cfscrape


## 2.8.4 (2016-12-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.3...2.8.4)
### Fixed
- Fix flexget-headless crashing on Windows. fix [#1556](https://github.com/Flexget/Flexget/issues/1556)
- Crashes on generating random URLs on Python 3


## 2.8.3 (2016-12-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.2...2.8.3)
### Fixed
- changed rss template to use relevant `tvdb_posters` field
- changed html templates to use relevant `tvdb_posters` field. Fixed [#1548](https://github.com/Flexget/Flexget/issues/1548)


## 2.8.2 (2016-12-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.1...2.8.2)
### Fixed
- Prevent task_notify from sending notifications when there are no accepted/failed entries.
- rendering a template no longer crashes if entry.task is None, fixes [#1545](https://github.com/Flexget/Flexget/issues/1545)


## 2.8.1 (2016-12-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.8.0...2.8.1)
### Fixed
- Prevent crash in imdb_list when trying to list_match against an entry without imdb_id
- notify - Deprecation notice appeared incorrectly
- pushover - Correctly catch and handle RequestException when its Response is None
- pushbullet - Correctly catch and handle RequestException when its Response is None


## 2.8.0 (2016-12-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.7.4...2.8.0)
### Fixed
- render - Removed string replacement

### Added
- npo_watchlist - Fetch more of the series data exposed by NPO.nl

### Changed
- Notifiers tweaks


## 2.7.4 (2016-12-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.7.3...2.7.4)
### Fixed
- archives plugin: treat IOErrors as “not a directory”. closes [#1525](https://github.com/Flexget/Flexget/issues/1525)
- entry render issue - Correctly create the `task_name` attribute. Fixes [#1540](https://github.com/Flexget/Flexget/issues/1540), Fixes [#1538](https://github.com/Flexget/Flexget/issues/1538)

### Added
- from_deluge - Allow user to specify extra keys wanted to be populated with from_deluge


## 2.7.3 (2016-12-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.7.2...2.7.3)
### Fixed
- apple_trailers: fixed some crashing caused by a typo


## 2.7.2 (2016-12-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.7.1...2.7.2)
### Changed
- api_trakt: now uses the new api url, api.trakt.tv


## 2.7.1 (2016-12-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.7.0...2.7.1)



## 2.7.0 (2016-12-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.9...2.7.0)
### Fixed
- couchpotato_list - Fixed crash due to corrupt CP data. Closed [#1444](https://github.com/Flexget/Flexget/issues/1444)

### Added
- join - Added join notifier plugin
- notify_crash - Added notify crash plugin
- notify - Added notify plugin
- Notifier plugin and interface

### Removed
- whatcd - Removed what.cd plugin

### Changed
- All notifier plugins have been completely refactored, schema changes


## 2.6.9 (2016-11-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.8...2.6.9)

## 2.6.8 (2016-11-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.7...2.6.8)

## 2.6.7 (2016-11-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.6...2.6.7)
### Changed
- pending_approval - Changed plugin operation  to a more correct one

### Fixed
- rtorrent: properly use the port from uri, fixes [#1522](https://github.com/Flexget/Flexget/issues/1522)
- terminal - Fixed wrong value check and wrapped TerminalTable in try block for `series show` CLI. Fixed [#1520](https://github.com/Flexget/Flexget/issues/1520)


## 2.6.6 (2016-11-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.5...2.6.6)

## 2.6.5 (2016-11-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.4...2.6.5)

## 2.6.4 (2016-11-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.3...2.6.4)
### Fixed
- terminal_table - Handle scenario that terminal is still too small after dropping and wrapping everything possible
- pending CLI - Fixed crash due to not dropping and/or wrapping correct columns
- terminal - Fixed crash when trying to word wrap a non str value

### Added
- [WebUI] Basic pending page
- pending CLI - Added `clear` action to deleted all pending entries


## 2.6.3 (2016-11-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.2...2.6.3)
### Added
- [pending_approval](/Plugins/pending_approval) - Pending approval plugin, CLI & API


## 2.6.2 (2016-11-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.1...2.6.2)
### Fixed
- formatdate - Fix format encoding
- require_field - Reject entry if field is None


## 2.6.1 (2016-11-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.6.0...2.6.1)
### Fixed
- fuzer - Fixed file size regex


## 2.6.0 (2016-11-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.22...2.6.0)
### Added
- imdb_watchlist - Readded new/old `imdb_watchlist`

### Changed
- [move](/Plugins/move)/[copy](/Plugins/copy) plugins: 
    - Changed option `filename` to `rename` since it caused issues with [filesystem](/Plugins/filesystem) plugin.
    - jinja2 replacement render issues will not abort task and not fallback to default.
- Daemon:
    - `flexget daemon reload` has been renamed to `flexget daemon reload-config` to avoid confusion.
    - `--config-autoreload` action for `flexget daemon start` has been renamed to `--autoreload-config`.
    - `flexget daemon enable-autoreload` and `flexget daemon disable-autoreload` have been removed as their use was limited and ill-conceived.

### Fixed
- crossmatch: no longer tries to match non-existing fields, fixes [#1503](https://github.com/Flexget/Flexget/issues/1503)
- api_tvdb - Language param was not passed to episode lookup


## 2.5.22 (2016-11-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.21...2.5.22)
### Fixed
- web server - Config changes now affect web server, no need to restart daemon
- clean_transmission: fixed the preserve tracker matching


## 2.5.21 (2016-11-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.20...2.5.21)
### Fixed
- transmission: fixed json decode error in py3, fixes [#1264](https://github.com/Flexget/Flexget/issues/1264)

### Changed
- aria2: no longer requiring that 'path' exists, closes [#1493](https://github.com/Flexget/Flexget/issues/1493)


## 2.5.20 (2016-11-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.19...2.5.20)
### Fixed
- clean_transmission: fixed crash when preserve_tracker is not set


## 2.5.19 (2016-11-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.18...2.5.19)
### Changed
- rtorrent: added support for Digest auth
- status - Status plugin and UI/API changes

## 2.5.18 (2016-11-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.17...2.5.18)
### Fixed
- [WebUI] Fixed 'No metadata found' showing on every series entry

## 2.5.17 (2016-11-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.16...2.5.17)
### Added
- exec - Added for_undecided
- transmission - Preserve torrents based on presence of trackers


## 2.5.16 (2016-11-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.15...2.5.16)

## 2.5.15 (2016-11-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.14...2.5.15)

## 2.5.14 (2016-11-06)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.13...2.5.14)
### Changed
- myepisodes has been refactored


## 2.5.13 (2016-11-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.12...2.5.13)

## 2.5.12 (2016-11-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.11...2.5.12)
### Added
- [WebUI] Added status page with latest task execution data
- Task Status API - Added include last execution flag
- API - Tasks status API

### Changed
- verify_ssl_certificates: warnings about disabling SSL verification will now be suppressed.


## 2.5.11 (2016-11-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.10...2.5.11)
### Fixed
- daemon: Automatically restart task queue if it crashes unexpectedly, related [#1254](https://github.com/Flexget/Flexget/issues/1254)
- Better string encoding in exec plugin. fix [#1295](https://github.com/Flexget/Flexget/issues/1295)
- rarbg - Set default language to 'en' when using thetvdb_lookup from rarbg. Closes [#1481](https://github.com/Flexget/Flexget/issues/1481)
- UI/API - Added relevant response header for correct etag generation


## 2.5.10 (2016-11-02)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.9...2.5.10)
### Changed
- api_tmdb - TMDB API fixes and changes

### Fixed
- api_bluray: (hopefully) fixed crashing when turning request into json, closes [#1479](https://github.com/Flexget/Flexget/issues/1479)


## 2.5.9 (2016-11-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.8...2.5.9)
### Added
- API - Added IRC endpoint and minor changes to CLI


## 2.5.8 (2016-10-31)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.7...2.5.8)
### Added
- pushover - Added html support, notification limit support and slightly more detailed logs

### Fixed
- irc: fixed crash when it cannot locate tracker file on github


## 2.5.7 (2016-10-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.6...2.5.7)
### Fixed
- guessit: suppress encoding errors caused by guessit and rebulk not handling unicode properly, related [#1298](https://github.com/Flexget/Flexget/issues/1298)
- pogcal_acquired: updated to new login url and fixed some soup, fixes [#1245](https://github.com/Flexget/Flexget/issues/1245)
- pogcal: include url in entry


## 2.5.6 (2016-10-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.5...2.5.6)
### Fixed
- discover: fixed a logging error where a wrong number of arguments were given, fixes [#1471](https://github.com/Flexget/Flexget/issues/1471)


## 2.5.5 (2016-10-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.4...2.5.5)
### Fixed
- torrent_alive: returns 0 if html is received, fixes [#1434](https://github.com/Flexget/Flexget/issues/1434)
- series CLI - Made series show download index visible with porcelain mode

### Changed
- [WebUI] Movies metadata is now fetched from TMDB instead of Trakt
- seen cli - Made cli search parse IMDB ID like seen add. Closes [#1427](https://github.com/Flexget/Flexget/issues/1427)

### Added
- [WebUI] Added database operations as a right side menu with different options


## 2.5.4 (2016-10-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.3...2.5.4)
### Fixed
- npo_watchlist - Added request error catching. Closes [#1462](https://github.com/Flexget/Flexget/issues/1462)
- api_tvdb - Improved logic for series that return with no title. Closed [#1466](https://github.com/Flexget/Flexget/issues/1466)
- web server - Updated import to match flask-login changes, updated requirement. Closed [#1467](https://github.com/Flexget/Flexget/issues/1467)
- web_server: temporarily locked flask-login to 0.3.2, related [#1467](https://github.com/Flexget/Flexget/issues/1467)
- Trakt lookup expired movie, returns trakt_released field now as Date field, same as when returned from database


## 2.5.3 (2016-10-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.2...2.5.3)
### Added
- Entry List - Entry list now merges all saved data on match

### Fixed
- tmdb_lookup: no longer crashes when release date is empty, fixes [#1456](https://github.com/Flexget/Flexget/issues/1456)
- seen CLI - Readded seen add method. Closes [#1463](https://github.com/Flexget/Flexget/issues/1463)


## 2.5.2 (2016-10-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.1...2.5.2)

## 2.5.1 (2016-10-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.5.0...2.5.1)
### Changed
- daemon: no longer automatically reloads config, can be enabled with `--config-autoreload` or new cli commands
- simplified `irc status`


## 2.5.0 (2016-10-22)
[all commits](https://github.com/Flexget/Flexget/compare/2.4.2...2.5.0)
### Fixed
- Fix CLI table and color behavior when a daemon is running. fix [#1457](https://github.com/Flexget/Flexget/issues/1457)


## 2.4.2 (2016-10-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.4.1...2.4.2)
### Fixed
- terminal - Fixed colorization when piping. Closes [#1361](https://github.com/Flexget/Flexget/issues/1361)

### Added
- API - TMDB lookup API
- thetvdb_lookup - Added languages lookup support. Closes [#1453](https://github.com/Flexget/Flexget/issues/1453)

### Changed
- [WebUI]Schedules gracefully handles disabled scheduler
- [WebUI] Series page gracefully handles failure to get metadata


## 2.4.1 (2016-10-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.4.0...2.4.1)
### Changed
- terminal - Force table type to be ASCII and remove all colors when not TTY. Related [#1223](https://github.com/Flexget/Flexget/issues/1223), Fixes [#1407](https://github.com/Flexget/Flexget/issues/1407)

### Fixed
- [Webui] Execute page now sorts the tasks by priority when streaming, preventing results from being added to another task

### Added
- [Webui] History and series pages now have sorting possibility
- corssmatch - Update Crossmatch with Exact (yes/no) search option
- nfo_lookup plugin - Get metadata from nfo file to aid IMDB search


## 2.4.0 (2016-10-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.46...2.4.0)
### Fixed
- [WebUI] Config editor regains focus after closing successful update dialog, fixes [#1451](https://github.com/Flexget/Flexget/issues/1451)
- movie list API - Changed logic to slice after sorting. Fixes [#1347](https://github.com/Flexget/Flexget/issues/1347)
- csv: no longer crashes in Python 3

### Changed
- Daemon will now auto-reload config file if it changes
- tmdb_released has been changed to a Date
- move/copy/delete: 'along' has been simplified and will pick all sibling files that are similar in name with the specified extensions
- API refactor


## 2.3.46 (2016-10-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.45...2.3.46)
### Fixed
- download: no longer crashes on permission errors, related [#1448](https://github.com/Flexget/Flexget/issues/1448)


## 2.3.45 (2016-10-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.44...2.3.45)
### Changed
- irc daemon: handle simultaneous announcements


## 2.3.44 (2016-10-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.43...2.3.44)
### Fixed
- piratebay: support size unit of "B"
- --debug-db: now supports SQLAlchemy 1.1.1+, fixes [#1439](https://github.com/Flexget/Flexget/issues/1439)
- pushbullet: properly format the api key in Python 3.4, fixes [#1445](https://github.com/Flexget/Flexget/issues/1445)
- internal series parser: SSEE format changes, eg. 1001 will be parsed as S10E01 if identified_by: ep is enabled


## 2.3.43 (2016-10-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.42...2.3.43)

## 2.3.42 (2016-10-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.41...2.3.42)
### Fixed
- irc daemon: no longer crashes when trying to url quote unicode


## 2.3.41 (2016-10-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.40...2.3.41)
### Fixed
- tvmaze: bad episode data no longer causes a crash due to MultipleResultsFound, fixes [#1433](https://github.com/Flexget/Flexget/issues/1433)


## 2.3.40 (2016-10-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.39...2.3.40)

## 2.3.39 (2016-09-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.38...2.3.39)
### Fixed
- WebUI - Fixed UI constantly called /server/version endpoint when navigating
- No longer crashes when checking for config modification on reruns


## 2.3.38 (2016-09-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.37...2.3.38)
### Changed
- bluray: no longer looks for release dates if movie_year is greater than current year
- regexp-list cli: default list is now "regexps" if no list is specified

### Fixed
- alpharatio: updated to new layout, fixes [#1420](https://github.com/Flexget/Flexget/issues/1420)


## 2.3.37 (2016-09-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.36...2.3.37)
### Fixed
- next_sonarr_episodes - Forgot to format string correctly. Closes [#1425](https://github.com/Flexget/Flexget/issues/1425)


## 2.3.36 (2016-09-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.35...2.3.36)
### Fixed
- rarbg: No longer converts search strings to bytes, fixes [#1251](https://github.com/Flexget/Flexget/issues/1251)
- manager - Revert changes that allow daemon to reload config as it was causing issues. Fixes [#1422](https://github.com/Flexget/Flexget/issues/1422) . Related to [#1299](https://github.com/Flexget/Flexget/issues/1299) ,[#1300](https://github.com/Flexget/Flexget/issues/1300)
- rtorrent: magnet uris are now passed properly as bytes, fixes [#1328](https://github.com/Flexget/Flexget/issues/1328)
- api_trakt: no longer crashes when a lookup returns no genres

### Changed
- WebUI - Deleting Seen Entry now requires confirmation


## 2.3.35 (2016-09-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.34...2.3.35)
### Fixed
- bumped the required python-dateutil version since 2.5.2 contains a bug in the date parser, fixes [#1393](https://github.com/Flexget/Flexget/issues/1393)
- thetvdb_lookup: workaround for the language error that sometimes happens, fixes [#1424](https://github.com/Flexget/Flexget/issues/1424)
- file size parsing now supports decimal separators, fixes [#1423](https://github.com/Flexget/Flexget/issues/1423)


## 2.3.34 (2016-09-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.33...2.3.34)
### Changed
- configure_series - Made `from` into a required schema property

### Fixed
- serienjunkies: no longer crashes when parsing language, fixes [#1409](https://github.com/Flexget/Flexget/issues/1409)
- movie list CLI - Fixed crash on generating new movie list on the fly
- proper_movies, exists_movie: now uses movie year when searching, fixes [#1351](https://github.com/Flexget/Flexget/issues/1351)
- imdb_lookup: imdb_languages field is now populated correctly


## 2.3.33 (2016-09-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.32...2.3.33)
### Added
- WebUI - add new movies, title now links to IMDB
- WebUI - search term to add a movie can now be cleared easily

### Fixed
- Prevent metainfo_content_size from crashing with an empty location. fix [#1403](https://github.com/Flexget/Flexget/issues/1403)
- Changed status to use local time, some mismatch with history will occur

### Changed
- WebUI - Execute results show a different icon for accepted/undecided results


## 2.3.32 (2016-09-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.31...2.3.32)
### Added
- WebUI - Seen entries can now be removed
- WebUi - History can now be filtered based on task name

### Changed
- web_server - Removed pyopenssl dep, use builtin cherrypy. Fixes [#1414](https://github.com/Flexget/Flexget/issues/1414)

### Fixed
- configure_series: Fixed SAWarning


## 2.3.31 (2016-09-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.30...2.3.31)
### Added
- Add ssl support to webserver

### Fixed
- Failing UI tests should work again

### Changed
- WebUI - New version available icon changed to question mark, as to not confuse users to be able to update using it


## 2.3.30 (2016-09-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.29...2.3.30)
### Changed
- Webui - Update available icon now links to Flexget's ChangeLog


## 2.3.29 (2016-09-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.28...2.3.29)
### Changed
- cached api - More detailed error responses. Related [#1410](https://github.com/Flexget/Flexget/issues/1410)

### Fixed
- cached api - Using config base dir instead of working dir. Fixes [#1410](https://github.com/Flexget/Flexget/issues/1410)
- daemon: reloading config now properly triggers a config change in tasks, fixes [#1406](https://github.com/Flexget/Flexget/issues/1406)

### Added
- irc: reloading config will only restart irc connections that contain changes


## 2.3.28 (2016-09-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.27...2.3.28)
### Added
- Movies can now be added to a list in the WebUI ([#1364](https://github.com/Flexget/Flexget/issues/1364))


## 2.3.27 (2016-09-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.26...2.3.27)
### Added
- [WebUI] Checking of actual semver, not just lazy comparison of strings
- version info is now shown in UI, icon is shown when new version is available (currently only does lazy string comparison, will change to actual semver check later)

### Fixed
- Adding new series and next_series_episodes workaround
- daemon: no longer crashes on older python 2.7, fixes [#1405](https://github.com/Flexget/Flexget/issues/1405)


## 2.3.26 (2016-09-13)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.25...2.3.26)
### Fixed
- Unknown options to flexget CLI commands now cause errors and show help. fix [#1404](https://github.com/Flexget/Flexget/issues/1404)
- pyload: no longer inexplicably throws error 91, fixes [#1136](https://github.com/Flexget/Flexget/issues/1136)


## 2.3.25 (2016-09-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.24...2.3.25)
### Fixed
- telegram - Fixed telegram parsing fallback. Closes [#1385](https://github.com/Flexget/Flexget/issues/1385)


## 2.3.24 (2016-09-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.23...2.3.24)
### Changed
- entry list cli - URL will be used and not original URL by default when adding new entry

### Added
- trakt_lookup: will now also add user ratings for season, series, ep and movies


## 2.3.23 (2016-09-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.22...2.3.23)
### Changed
- npo_watchlist: Rewrite, after big changes to npo.nl


## 2.3.22 (2016-09-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.21...2.3.22)
### Changed
- qbittorrent: Send torrent file instead of url if possible, fixes [#1390](https://github.com/Flexget/Flexget/issues/1390)

### Added
- convert_magnet: new plugin for converting magnets to torrents using libtorrent

### Fixed
- download: fix error handling in py3


## 2.3.21 (2016-09-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.20...2.3.21)
### Added
- server api - Added latest flexget version to response


## 2.3.20 (2016-09-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.19...2.3.20)

## 2.3.19 (2016-09-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.18...2.3.19)

### Added
- Revert " server api - Added latest flexget version to `/version/` endpoint"


## 2.3.18 (2016-09-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.17...2.3.18)
### Fixed
- cached api - Fixed ApiError format
- trakt: no longer crashes because of a database error, see [#1191](https://github.com/Flexget/Flexget/issues/1191)


## 2.3.17 (2016-09-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.16...2.3.17)
### Fixed
- subtitle_list: will no longer spit out directories when used as input
- subtitle_list: fixed recursion depth=1 such that it does no recursion

### Added
- Created cached endpoint and util
- subtitle_list: added validation to recursion_depth. Must be greater than 0.
- subliminal: added test mode so subtitles are not downloaded with --test


## 2.3.16 (2016-09-01)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.15...2.3.16)
### Changed
- [WebUI] Movies are now sorted from A-Z
- [WebUI] Series are now sorted from A-Z


## 2.3.15 (2016-08-31)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.14...2.3.15)
### Fixed
- trakt_list: Adding episodes to a trakt list no longer requires a lookup


## 2.3.14 (2016-08-30)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.13...2.3.14)
### Added
- reorder_quality plugin

### Fixed
- retry_failed could cause crash by datetime overflow, cap retry to 30 days

### Changed
- Symlink plugin can now be se to ignore existing links instead of failing


## 2.3.13 (2016-08-29)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.12...2.3.13)
### Fixed
- max_reruns: will now set the old max reruns value properly after task execution
- Command history with --short no longer leaves out last item
- regexp_list: fixed delete on list_match not working

### Changed
- run_task: Changed schema to allow multiple tasks and fixed some bugs
- rarbg: will no longer log error when imdb id is not found when searching


## 2.3.12 (2016-08-28)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.11...2.3.12)
### Fixed
- series cli - Added check for existence of table parser. Fixes [#1378](https://github.com/Flexget/Flexget/issues/1378)
- seen cli - Fix crash on no table data. Fixes [#1373](https://github.com/Flexget/Flexget/issues/1373)
- fuzer - Raise plugin error in case main results table could not be found.

### Added
- New categories in RarBG search plugin
- New AlphaRatio search plugin

### Changed
- trakt_list: better error message when trying to use episodes type for collection list, closes [#1380](https://github.com/Flexget/Flexget/issues/1380)
- movie parser: Improved year and propers parsing


## 2.3.11 (2016-08-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.10...2.3.11)
### Fixed
- piratebay: No longer crashes because of unexpected html tags, fixes [#1359](https://github.com/Flexget/Flexget/issues/1359)


## 2.3.10 (2016-08-27)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.9...2.3.10)
### Fixed
- regexp_list: list and purge no longer crash on non-existing lists


## 2.3.9 (2016-08-26)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.8...2.3.9)
### Fixed
- Table width on command `failed`

### Added
- regexp_list: added cli commands


## 2.3.8 (2016-08-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.7...2.3.8)
### Fixed
- [WebUI] Fixed confirmation dialogs, they now correctly show the content again
- terminal - Correctly remove colors on porcelain and on no TTY. Fixes [#1361](https://github.com/Flexget/Flexget/issues/1361)


## 2.3.7 (2016-08-25)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.6...2.3.7)
### Fixed
- api_bluray: no longer crashes when movie contains very little information, fixes [#1353](https://github.com/Flexget/Flexget/issues/1353)
- iptorrents - Fix plugin iptorrents, fixes [#1368](https://github.com/Flexget/Flexget/issues/1368)


## 2.3.6 (2016-08-24)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.5...2.3.6)
### Fixed
- myepiaodes - Adjust myepisodes to new tvdb plugin api
- movie list CLI - Fixed crash when adding to new list
- Restored seen search fields. [#1362](https://github.com/Flexget/Flexget/issues/1362)

### Added
- IMDB Search API


## 2.3.5 (2016-08-23)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.4...2.3.5)
### Fixed
- seen cli - Added missing fields. Fixes [#1362](https://github.com/Flexget/Flexget/issues/1362)
- movie list API - Fixed crash when not sending identifiers key. Fixes [#1363](https://github.com/Flexget/Flexget/issues/1363)
- api_tvmaze - Broader exception handling
- morethantv: content_size is now properly set in entries

### Added
- imdb list - Added support for video game format. Closed [#1355](https://github.com/Flexget/Flexget/issues/1355)


## 2.3.4 (2016-08-21)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.3...2.3.4)
### Fixed
- search plugins: no longer crashes on single digit sizes eg. "1 GiB", fixes [#1359](https://github.com/Flexget/Flexget/issues/1359)
- irc: cli `status all` now only prints once

### Added
- re-added rutracker plugin


## 2.3.3 (2016-08-20)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.2...2.3.3)
### Added
- irc: added CLI commands for restarting, stopping and checking irc connections


## 2.3.2 (2016-08-19)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.1...2.3.2)
### Fixed
- irc: putting ~ (tilde) in tracker config path no longer fails to find it on disk
- irc: specifying tracker file by name only will no longer fail to find it on disk


## 2.3.1 (2016-08-18)
[all commits](https://github.com/Flexget/Flexget/compare/2.3.0...2.3.1)
### Fixed
- series: Fix crash when using guessit parser on shows with 'Part X' identifiers. fix [#1326](https://github.com/Flexget/Flexget/issues/1326)
- aria2 won't crash on jinja2 render errors
- Make aria2 respect --test mode again.
- aria2 - Fix aria2 plugin on python 3.
- piratebay entry size is now parsed correctly
- api_bluray: bluray lookup and estimator no longer crash when info not found, fixes [#1352](https://github.com/Flexget/Flexget/issues/1352) [#1353](https://github.com/Flexget/Flexget/issues/1353)
- [WebUI] Locked all bower deps to patch level. fixes [#1350](https://github.com/Flexget/Flexget/issues/1350)


## 2.3.0 (2016-08-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.22...2.3.0)
### Fixed
- fixed square brackets messing up move's along, fixes [#1348](https://github.com/Flexget/Flexget/issues/1348)
- IMDB List - Added more supported types. Fixes [#1343](https://github.com/Flexget/Flexget/issues/1343)

### Changed
- webrip is now considered better than screeners
- Many CLI commands now have nice formatted table output
- CLI command `flexget trakt show` has been renamed to `flexget trakt list`
- discover `release_estimations` now defaults to `strict` meaning anything with no release date or one that lies in the future will not be included in the search
- discover will now keep searching for new episodes until it fails to find any (maximum 100 runs). Can be set to the old behaviour with `max_reruns` plugin.
- [Aria2](/Plugins/aria2) is drastically simplified and many features are removed.

### Removed
- Removed `movie_queue` and all related plugins.
- Removed `imdb_required` plugin, switch to `imdb_lookup` and `require_field`
- Removed `subtitle_queue` plugin
- Removed `rutracker`  plugin
- Removed `torrentz` plugin
- Removed `newzleech` plugin
- Removed `publichd` plugin
- Removed `bt-chat` plugin
- Removed `btjunkie` plugin
- Removed `isohunt` plugin
- Removed `redskunk` plugin
- Removed `stmusic` plugin

### Added
- added blu-ray.com movie estimator (takes priority over the old one)
- blu-ray.com lookup (`bluray_lookup`)


## 2.2.22 (2016-08-17)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.21...2.2.22)
### Fixed
- html plugin will now properly dump the contents if configured to
- form - Solved TypeError Issue. Fixes [#1344](https://github.com/Flexget/Flexget/issues/1344)


## 2.2.21 (2016-08-16)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.20...2.2.21)
### Fixed
- IMDB list - Added `documentary` type to be parsed as movie. Fixes [#1343](https://github.com/Flexget/Flexget/issues/1343)
- Fuzer - Fixed updated site layout


## 2.2.20 (2016-08-15)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.19...2.2.20)

## 2.2.19 (2016-08-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.18...2.2.19)
### Changed
- Allow use of `now` in email plugin templates. fix [#1335](https://github.com/Flexget/Flexget/issues/1335)


## 2.2.18 (2016-08-14)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.17...2.2.18)
### Fixed
- imdb list - Correction IMDb login fixes [#1321](https://github.com/Flexget/Flexget/issues/1321)


## 2.2.17 (2016-08-12)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.16...2.2.17)
### Fixed
- irc: Fixed unicode errors when reading tracker file
- irc: Fixed KeyError when extracting tags from announcement

### Changed
- irc: tracker_file option is no longer case sensitive nor does it require .tracker extension


## 2.2.16 (2016-08-11)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.15...2.2.16)
### Added
- Plex - Added two new fields


## 2.2.15 (2016-08-10)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.14...2.2.15)
### Fixed
- Pushbullet: Fixed api key being invalid in Py3, fixes [#1320](https://github.com/Flexget/Flexget/issues/1320)


## 2.2.14 (2016-08-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.13...2.2.14)
### Fixed
- tvmaze and tmdb caches are no longer cleared on each run


## 2.2.13 (2016-08-09)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.12...2.2.13)
### Fixed
- Fixed crash in trakt plugins with latest version of requests library.


## 2.2.12 (2016-08-08)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.11...2.2.12)

## 2.2.11 (2016-08-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.10...2.2.11)
### Fixed
- move - 'files' and 'subdirs' no longer crash on single strings
- html - fixed regular expr used to create title from url, really fixes [#1250](https://github.com/Flexget/Flexget/issues/1250)

### Changed
- Subliminal plugin now finds embedded subtitles (again). Also fixed single mode when found language is undefined.

### Added
- Prowl - Allow the sending of the prowl url parameter


## 2.2.10 (2016-08-07)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.9...2.2.10)
### Added
- Plex - Populate series info for Plex episodes


## 2.2.9 (2016-08-05)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.8...2.2.9)
### Fixed
- Html plugin can create titles from magnet links again. fixes [#1250](https://github.com/Flexget/Flexget/issues/1250)


## 2.2.8 (2016-08-04)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.7...2.2.8)

## 2.2.7 (2016-08-03)
[all commits](https://github.com/Flexget/Flexget/compare/2.2.6...2.2.7)

## 2.2.6 (2016-08-03)
[all commits](https://github.com/Flexget/Flexget/compare/1501a7d622a3fff4dd9588cda8e15dfe770791b6...0d110294637c5edd42dbf63179b3595dfa8e43c2)

## 2.2.5 (2016-08-02)
[all commits](https://github.com/Flexget/Flexget/compare/c79e6c077a76bf810ccbdb2715c92cfa86064248...1501a7d622a3fff4dd9588cda8e15dfe770791b6)
### Fixed
- Requrie a version of Beautifulsoup4 that can handle different html5lib versions. fix [#1309](https://github.com/Flexget/Flexget/issues/1309)


## 2.2.4 (2016-08-01)
[all commits](https://github.com/Flexget/Flexget/compare/7926bcc5da24cbbe9e689c19a940aa3862aca7be...c79e6c077a76bf810ccbdb2715c92cfa86064248)
### Fixed
- 'local' is now strictly a boolean


## 2.2.3 (2016-07-31)
[all commits](https://github.com/Flexget/Flexget/compare/426fe0bf6611fc4fde00db0687ec33708943808c...7926bcc5da24cbbe9e689c19a940aa3862aca7be)
### Fixed
- tvmaze_api - Removed searching from cache via airdate. Fixes [#1305](https://github.com/Flexget/Flexget/issues/1305)


## 2.2.2 (2016-07-29)
[all commits](https://github.com/Flexget/Flexget/compare/19f63cfabcf1b7d877661841539dac642784792e...426fe0bf6611fc4fde00db0687ec33708943808c)

## 2.2.1 (2016-07-28)
[all commits](https://github.com/Flexget/Flexget/compare/986aa70f9bc80209adc796ec14a3a0730baa6ef0...19f63cfabcf1b7d877661841539dac642784792e)

## 2.2.0 (2016-07-27)
[all commits](https://github.com/Flexget/Flexget/compare/ef190de036680eee0826abe4c1604e37676e3f86...986aa70f9bc80209adc796ec14a3a0730baa6ef0)
### Fixed
- require_field - Improve check logic.
- require_field - Do not implicitly convert to bool.

### Changed
- move/copy/delete 'along' now supports subdirs


## 2.1.25 (2016-07-26)
[all commits](https://github.com/Flexget/Flexget/compare/9342a97dd33817bde8036fa033bcf92f5affbaa7...ef190de036680eee0826abe4c1604e37676e3f86)
### Fixed
- [WebUI] Series episodes block incorrectly cutting of series row
- list match - Tighter schema
- **plugins API** - Makes args case insensitive


## 2.1.24 (2016-07-25)
[all commits](https://github.com/Flexget/Flexget/compare/ff7845498973ad60e44ea1ced9f1c406d050d4d8...9342a97dd33817bde8036fa033bcf92f5affbaa7)
### Fixed
- **fuzer** - Did not return results correctly


## 2.1.23 (2016-07-24)
[all commits](https://github.com/Flexget/Flexget/compare/a95e40937a4d5a5efce0302fb04d671d27cb832f...ff7845498973ad60e44ea1ced9f1c406d050d4d8)
### Fixed
- Make tail plugin work consistenly with unicode on py2/3. fix [#1269](https://github.com/Flexget/Flexget/issues/1269)
- telegram - Changed plugin to be an output plugin and not an exit plugin
- database API - Fixed return object to be a list

### Changed
- Tail plugin defaults to utf8 instead of ascii encoding


## 2.1.22 (2016-07-23)
[all commits](https://github.com/Flexget/Flexget/compare/ae8ef4e20e36b90ca2896bdc123ebb09f89f0a88...a95e40937a4d5a5efce0302fb04d671d27cb832f)

## 2.1.21 (2016-07-23)
[all commits](https://github.com/Flexget/Flexget/compare/69f3550e7fd600727150e32f63f004d7c590b458...ae8ef4e20e36b90ca2896bdc123ebb09f89f0a88)
### Fixed
- changed pushbullet error logging, fixes [#1225](https://github.com/Flexget/Flexget/issues/1225)
- irc will now properly try to reconnect again
- IMDB list - Correctly set type for different IMDB entities. Fixes [#1270](https://github.com/Flexget/Flexget/issues/1270)
- clean_source now uses old location, fixes  [#1284](https://github.com/Flexget/Flexget/issues/1284)
- Stricter episode matching, finally fixes [#1111](https://github.com/Flexget/Flexget/issues/1111)
- thetvdb_favorites deprecation message no longer shows for thetvdb_list
- fuzer - Changed logic to use the new search API

### Changed
- added web quality, closes [#1218](https://github.com/Flexget/Flexget/issues/1218)
- fuzer -Refactor and added support for search via imdb_id


## 2.1.20 (2016-07-22)
[all commits](https://github.com/Flexget/Flexget/compare/c6cd875e4f2a686266ab3f254cb55ab12801d3ba...69f3550e7fd600727150e32f63f004d7c590b458)
### Fixed
- changed pushbullet error logging, fixes [#1225](https://github.com/Flexget/Flexget/issues/1225)
- irc will now properly try to reconnect again
- manual plugin - Manual plugin never aborted any task. Fixes [#1291](https://github.com/Flexget/Flexget/issues/1291)

### Changed
- added web quality, closes [#1218](https://github.com/Flexget/Flexget/issues/1218)


## 2.1.19 (2016-07-21)
[all commits](https://github.com/Flexget/Flexget/compare/0c951c0d5630c2450151d371265599c5e89990c7...c6cd875e4f2a686266ab3f254cb55ab12801d3ba)

## 2.1.18 (2016-07-20)
[all commits](https://github.com/Flexget/Flexget/compare/da6f88c37348b48879ff84679cb93e72185a0d0c...0c951c0d5630c2450151d371265599c5e89990c7)

## 2.1.17 (2016-07-19)
[all commits](https://github.com/Flexget/Flexget/compare/d0cb205a7e1cb370bb897a73c4855231e8d609c3...da6f88c37348b48879ff84679cb93e72185a0d0c)
### Fixed
- IMDB list - Correctly set type for different IMDB entities. Fixes [#1270](https://github.com/Flexget/Flexget/issues/1270)
- clean_source now uses old location, fixes  [#1284](https://github.com/Flexget/Flexget/issues/1284)


## 2.1.16 (2016-07-18)
[all commits](https://github.com/Flexget/Flexget/compare/79b16409667d233f4abb9a65496602759156031e...d0cb205a7e1cb370bb897a73c4855231e8d609c3)
### Changed
- fuzer -Refactor and added support for search via imdb_id

### Fixed
- Stricter episode matching, finally fixes [#1111](https://github.com/Flexget/Flexget/issues/1111)


## 2.1.15 (2016-07-17)
[all commits](https://github.com/Flexget/Flexget/compare/481ddcd11c9707656b013191cb0eb1c39c90d43b...79b16409667d233f4abb9a65496602759156031e)
### Fixed
- thetvdb_favorites deprecation message no longer shows for thetvdb_list
- fuzer - Changed logic to use the new search API
- fuzer - Fixed incorrect search pattern

### Changed
- Allow manipulate to run in modify phase
- Allow setting filename with config in download plugin


## 2.1.14 (2016-07-17)
[all commits](https://github.com/Flexget/Flexget/compare/da203f0bf763280d8555e06270dd70ef965034ef...481ddcd11c9707656b013191cb0eb1c39c90d43b)
### Changed
- only join chan on invite if it's in the list


## 2.1.13 (2016-07-15)
[all commits](https://github.com/Flexget/Flexget/compare/2bbda3456e5e8aff3cefa2c4f988017ca24a52cd...da203f0bf763280d8555e06270dd70ef965034ef)
### Fixed
- Pin html5lib version to prevent bs4 bug.


## 2.1.12 (2016-07-14)
[all commits](https://github.com/Flexget/Flexget/compare/409b4b193182f4d0330d055e8399e69ea6868af8...2bbda3456e5e8aff3cefa2c4f988017ca24a52cd)
### Changed
- no more log "spam", rip decorator


## 2.1.11 (2016-07-13)
[all commits](https://github.com/Flexget/Flexget/compare/9550514bc323c92dfe171e60588e80281223f77d...409b4b193182f4d0330d055e8399e69ea6868af8)
### Fixed
- irc plugin will not try to hash an empty config, fixes [#1274](https://github.com/Flexget/Flexget/issues/1274)
- operation did not complete read fixed


## 2.1.10 (2016-07-13)
[all commits](https://github.com/Flexget/Flexget/compare/aa7f859d1dc20bee818250f38059fe63d24de73f...9550514bc323c92dfe171e60588e80281223f77d)

## 2.1.9 (2016-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/908866d0271d3d3a62007875c67746b1a882a415...aa7f859d1dc20bee818250f38059fe63d24de73f)
### Fixed
- Fuzer Encode password before hashing

### Changed
- download and move now set 'location' field


## 2.1.8 (2016-07-11)
[all commits](https://github.com/Flexget/Flexget/compare/47227877cb277bdcd2bd0f53a88f07b5116faa78...908866d0271d3d3a62007875c67746b1a882a415)

## 2.1.7 (2016-07-07)
[all commits](https://github.com/Flexget/Flexget/compare/9f55caa5fb82090fa362175cfb09e4fd89444e9a...47227877cb277bdcd2bd0f53a88f07b5116faa78)
### Added
- qbittorent - Added ability to not fail html content links

### Fixed
- tvdb - TVDB lookup did not correctly lookup specials.
- tail - Open file as binary. Fixes [#1269](https://github.com/Flexget/Flexget/issues/1269)


## 2.1.6 (2016-07-04)
[all commits](https://github.com/Flexget/Flexget/compare/0d0c20399132d147c586060b9d67cc37102b949c...9f55caa5fb82090fa362175cfb09e4fd89444e9a)
### Fixed
- movie list - explicitly check for movie year. Fixes [#1266](https://github.com/Flexget/Flexget/issues/1266)


## 2.1.5 (2016-07-04)
[all commits](https://github.com/Flexget/Flexget/compare/73b1bf8c9077de0195b12896e20a94949283056d...0d0c20399132d147c586060b9d67cc37102b949c)
### Fixed
- api - Added missing swagger error schema doc for py3
- execute api - Fixed no_cache attribute not stored as expected
- telegram - Fixed telegram error import. Fixes [#1262](https://github.com/Flexget/Flexget/issues/1262)

### Added
- kat - Added anime category


## 2.1.4 (2016-06-29)
[all commits](https://github.com/Flexget/Flexget/compare/4730666e772c0be37a3035f03a208c8df31ff265...73b1bf8c9077de0195b12896e20a94949283056d)

## 2.1.3 (2016-06-28)
[all commits](https://github.com/Flexget/Flexget/compare/a7c6ff200ccb235621994e498f772b443320a506...4730666e772c0be37a3035f03a208c8df31ff265)
### Fixed
- tl - Catch request errors


## 2.1.2 (2016-06-28)
[all commits](https://github.com/Flexget/Flexget/compare/b96962025006ed2a1c6732f0e384d626d1e808ea...a7c6ff200ccb235621994e498f772b443320a506)
### Changed
- allow_dir is only used when adding to the subtitle list

### Fixed
- raw_config - Made endpoint much more robust


## 2.1.1 (2016-06-24)
[all commits](https://github.com/Flexget/Flexget/compare/c76026cdf6b62a8ba326f65496b80788fd34bb84...b96962025006ed2a1c6732f0e384d626d1e808ea)

## 2.1.0 (2016-06-23)
[all commits](https://github.com/Flexget/Flexget/compare/8650012fc0b8aa04756090a01ed86edb6448a90c...c76026cdf6b62a8ba326f65496b80788fd34bb84)
### Fixed
- raw_config API - Fixed py3 compatibility
- API - Response description cannot be null, default is now `Success`. Fixes [#1182](https://github.com/Flexget/Flexget/issues/1182)


## 2.0.51 (2016-06-22)
[all commits](https://github.com/Flexget/Flexget/compare/1727d5618aac4606d506963e78efdd6ee74f2e94...8650012fc0b8aa04756090a01ed86edb6448a90c)
### Fixed
- fixed bad if-statement regarding trakt_released, fixes [#1236](https://github.com/Flexget/Flexget/issues/1236)


## 2.0.50 (2016-06-22)
[all commits](https://github.com/Flexget/Flexget/compare/4aa58b8fb2dfe28239834b035da973a695d68ed0...1727d5618aac4606d506963e78efdd6ee74f2e94)
### Fixed
- Force empty list instead of None in genres and translations, fixes [#1219](https://github.com/Flexget/Flexget/issues/1219)

### Added
- server/raw_config - Added raw config endpoint


## 2.0.49 (2016-06-20)
[all commits](https://github.com/Flexget/Flexget/compare/a786a62de34487bf771d20111ca342170b966473...4aa58b8fb2dfe28239834b035da973a695d68ed0)
### Fixed
- transmission plugin on python 2 with non-ascii paths fix [#1237](https://github.com/Flexget/Flexget/issues/1237)


## 2.0.48 (2016-06-16)
[all commits](https://github.com/Flexget/Flexget/compare/a06552448280d146842b51d82dadad9004eaa2b5...a786a62de34487bf771d20111ca342170b966473)
### Changed
- trakt lookup - Changed some trakt lookup fields to correctly reflect data
- movie list - Added ability for movie list to parse movie title if no identifiers were present

### Added
- added some requested features to subtitle_list, closes [#1224](https://github.com/Flexget/Flexget/issues/1224)


## 2.0.47 (2016-06-16)
[all commits](https://github.com/Flexget/Flexget/compare/dbc2d97f5268b2170a5b55694d3035304b616258...a06552448280d146842b51d82dadad9004eaa2b5)
### Fixed
- entry list CLI - Made entry list CLI syntax consistent with movie list CLI

### Added
- metainfo_movie - Added metainfo_movie plugin


## 2.0.46 (2016-06-14)
[all commits](https://github.com/Flexget/Flexget/compare/3edeedd2a5e3dc1a6a34415c56afc040c768d2bb...dbc2d97f5268b2170a5b55694d3035304b616258)
### Fixed
- newznab - Correctly search for series name. Fixes [#1217](https://github.com/Flexget/Flexget/issues/1217)
- API - Custom JSON formats and blank payload passed non serializable error messages. Fixes [#1235](https://github.com/Flexget/Flexget/issues/1235)


## 2.0.45 (2016-06-14)
[all commits](https://github.com/Flexget/Flexget/compare/0ffe9ffbc71cedb589569e95b631a8ea6874d731...3edeedd2a5e3dc1a6a34415c56afc040c768d2bb)

## 2.0.44 (2016-06-13)
[all commits](https://github.com/Flexget/Flexget/compare/95461c2a8ebff6d65e5846df9872d1274eb66cac...0ffe9ffbc71cedb589569e95b631a8ea6874d731)
### Added
- movie list - Added `added` attribute to movie entry


## 2.0.43 (2016-06-13)
[all commits](https://github.com/Flexget/Flexget/compare/275a162ef94e227f7dac70425b73a0113b0a3219...95461c2a8ebff6d65e5846df9872d1274eb66cac)
### Fixed
- fix pushbullet crash on python 3 fix [#1225](https://github.com/Flexget/Flexget/issues/1225)
- crash with html input plugin when generating titles from url. fix [#1227](https://github.com/Flexget/Flexget/issues/1227)
- Transmission plugin now works properly on python 3. fix [#1100](https://github.com/Flexget/Flexget/issues/1100)


## 2.0.42 (2016-06-11)
[all commits](https://github.com/Flexget/Flexget/compare/d240ee56641d6aab62d81aad82558c2224473882...275a162ef94e227f7dac70425b73a0113b0a3219)
### Fixed
- return response from get wrapper


## 2.0.41 (2016-06-07)
[all commits](https://github.com/Flexget/Flexget/compare/3452e801f35e61c2530ad8c3fbf69f3bb1e84c31...d240ee56641d6aab62d81aad82558c2224473882)

## 2.0.40 (2016-06-02)
[all commits](https://github.com/Flexget/Flexget/compare/001deaac46bf44198ce27f160e91f664e3e0df64...3452e801f35e61c2530ad8c3fbf69f3bb1e84c31)
### Fixed
- Revert " qualities - Add regex to correctly match webrip quality. Fixes [#1218](https://github.com/Flexget/Flexget/issues/1218)"
- qualities - Add regex to correctly match webrip quality. Fixes [#1218](https://github.com/Flexget/Flexget/issues/1218)


## 2.0.39 (2016-06-01)
[all commits](https://github.com/Flexget/Flexget/compare/6a77ca315dae0c40d384aca5ec7d47ed45a7d97a...001deaac46bf44198ce27f160e91f664e3e0df64)
### Fixed
- imdb list -Forgot sending cookies with list fetch requests
- newnzab - Fixed forcing tvrage ID to be mandatory. Fixes [#1217](https://github.com/Flexget/Flexget/issues/1217)
- API - Change all endpoints to include a trailing slash. Fixes [#1215](https://github.com/Flexget/Flexget/issues/1215)


## 2.0.38 (2016-05-31)
[all commits](https://github.com/Flexget/Flexget/compare/83146096b038ac9fecc5e0d5d9ec1fda2f1e29d7...6a77ca315dae0c40d384aca5ec7d47ed45a7d97a)

## 2.0.37 (2016-05-30)
[all commits](https://github.com/Flexget/Flexget/compare/526de34606ba0f002bd3a0ac3e592f0d04fb7740...83146096b038ac9fecc5e0d5d9ec1fda2f1e29d7)
### Fixed
- - sceper - Wrong string format. Fixes [#1210](https://github.com/Flexget/Flexget/issues/1210)
- flask - Updated calling flask.ext to new method due to flask upgrade to 0.11 to get rid of deprecation warning.
- - imdb_list - Enabled imdb_list to cache credentials per login name ([#1209](https://github.com/Flexget/Flexget/issues/1209)). Fixes [#1109](https://github.com/Flexget/Flexget/issues/1109)


## 2.0.36 (2016-05-30)
[all commits](https://github.com/Flexget/Flexget/compare/062b5a36b9ecdf47eca17e90972430833d7b4020...526de34606ba0f002bd3a0ac3e592f0d04fb7740)
### Fixed
- iptorrents - Fix invalid search string generation, update base_url to use HTTPS


## 2.0.35 (2016-05-28)
[all commits](https://github.com/Flexget/Flexget/compare/4f3e816515d3fe8e21760234f9059013ef077e99...062b5a36b9ecdf47eca17e90972430833d7b4020)

## 2.0.34 (2016-05-26)
[all commits](https://github.com/Flexget/Flexget/compare/9834ccdf821544d23045f57ce6cc717b0a083c94...4f3e816515d3fe8e21760234f9059013ef077e99)

## 2.0.33 (2016-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/62fecfcb83db0f83d430c6c2e80906d232fac3ae...9834ccdf821544d23045f57ce6cc717b0a083c94)
### Fixed
- - movie_list - Added ability to strip_year. Closes [#1128](https://github.com/Flexget/Flexget/issues/1128)


## 2.0.32 (2016-05-25)
[all commits](https://github.com/Flexget/Flexget/compare/c70354070ff5754675f0b1f46b9048310b2f6e77...62fecfcb83db0f83d430c6c2e80906d232fac3ae)
### Fixed
- thetvdb_lookup - api_tvdb did not support date type series lookups. Fixed [#1036](https://github.com/Flexget/Flexget/issues/1036)


## 2.0.31 (2016-05-24)
[all commits](https://github.com/Flexget/Flexget/compare/08e651b880ac7ce3a0b81775c3035ed18bcf39cb...c70354070ff5754675f0b1f46b9048310b2f6e77)

## 2.0.30 (2016-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/2829c33cc6f224595a927f9f665c0ecccb49de27...08e651b880ac7ce3a0b81775c3035ed18bcf39cb)

## 2.0.29 (2016-05-22)
[all commits](https://github.com/Flexget/Flexget/compare/707074dde18cacfb16bec0a3876ce0c38785ca60...2829c33cc6f224595a927f9f665c0ecccb49de27)

## 2.0.28 (2016-05-20)
[all commits](https://github.com/Flexget/Flexget/compare/9beccc2fc78e66e82c298c4ef3fc92890554e689...707074dde18cacfb16bec0a3876ce0c38785ca60)

## 2.0.27 (2016-05-19)
[all commits](https://github.com/Flexget/Flexget/compare/e3220ba202bb9c08ebe3c9e5466d955c6cfef93b...9beccc2fc78e66e82c298c4ef3fc92890554e689)
### Removed
- send_telegram - Removed telegram CLI operations as they were accessing config directly

### Fixed
- - exec - Now function was needlessly added to global jinja2 env. Fixes [#878](https://github.com/Flexget/Flexget/issues/878)


## 2.0.26 (2016-05-18)
[all commits](https://github.com/Flexget/Flexget/compare/a3f1642d5e55df7befd60561c818a27013cd0c5c...e3220ba202bb9c08ebe3c9e5466d955c6cfef93b)
### Fixed
- Fix bad search results from t411 plugin. fix [#1178](https://github.com/Flexget/Flexget/issues/1178)
- execute API - Correctly pass `now` option. Closes [#1132](https://github.com/Flexget/Flexget/issues/1132)


## 2.0.25 (2016-05-17)
[all commits](https://github.com/Flexget/Flexget/compare/911b48dbfe710df447493e7392d819bba023fb98...a3f1642d5e55df7befd60561c818a27013cd0c5c)
### Fixed
- trakt api - Translations lookup was too broad
- trakt lookup - Translations lookup was incorrect, added test
- ftp_list -Fixed param name
- ftp_list - Added logic to avoid unnecessary recursion

### Added
- - trakt lookup API - Added ability to return translations

### Changed
- trakt lookup API - Changed movies endpoint url


## 2.0.24 (2016-05-17)
[all commits](https://github.com/Flexget/Flexget/compare/542e9f9d983c7803545da9f2e8ce8110452f9c5c...911b48dbfe710df447493e7392d819bba023fb98)
### Fixed
- save search results in lowercase, fixes [#1186](https://github.com/Flexget/Flexget/issues/1186)
- simple_persistence upgrade, fixes [#1133](https://github.com/Flexget/Flexget/issues/1133)
- - cron_env - Lower case string comparison. Fixes [#1185](https://github.com/Flexget/Flexget/issues/1185)
- ftp_list - No longer iterating over all dirs, added options for recursion and recursion depth. Closed [#1162](https://github.com/Flexget/Flexget/issues/1162)
- Only send savepath and label to QBittorrent if available, fixes [#1166](https://github.com/Flexget/Flexget/issues/1166)

### Changed
- movie_list CLI - Added movie lookup and set default movie list name to `movies`
- movie_list CLI - Made `list_name` and `movie_title` positional params
- ftp_list - Changed `use_ssl` to just `ssl`
- ftp_list - Removed `regexp` option as filtering should be done on filter phase


## 2.0.23 (2016-05-15)
[all commits](https://github.com/Flexget/Flexget/compare/124ffa67dcee4848086351f33ed26e745ecabf48...542e9f9d983c7803545da9f2e8ce8110452f9c5c)

## 2.0.22 (2016-05-15)
[all commits](https://github.com/Flexget/Flexget/compare/912cfbde0a2fe25804d4a5c2d11be1f22bfb411b...124ffa67dcee4848086351f33ed26e745ecabf48)

## 2.0.21 (2016-05-13)
[all commits](https://github.com/Flexget/Flexget/compare/108fe75531c42e75623e033aa00c2150b04f0a6b...912cfbde0a2fe25804d4a5c2d11be1f22bfb411b)

## 2.0.20 (2016-05-12)
[all commits](https://github.com/Flexget/Flexget/compare/d2c089b7763a8d99afb58822f6d7063c674322b4...108fe75531c42e75623e033aa00c2150b04f0a6b)

## 2.0.19 (2016-05-11)
[all commits](https://github.com/Flexget/Flexget/compare/ac79ec11a0f2dbf9968a21c23f00605d8beb1721...d2c089b7763a8d99afb58822f6d7063c674322b4)
### Fixed
- quality plugin now recognizes 'unknown' quality as a quality.


## 2.0.18 (2016-05-11)
[all commits](https://github.com/Flexget/Flexget/compare/0b195dd77be7feeb2dce071d9787beff1c334c63...ac79ec11a0f2dbf9968a21c23f00605d8beb1721)
### Fixed
- fix crash in torrent_alive fix [#1117](https://github.com/Flexget/Flexget/issues/1117)


## 2.0.17 (2016-05-10)
[all commits](https://github.com/Flexget/Flexget/compare/066dd7fedba43031f3fbce61b534e0cc472149ab...0b195dd77be7feeb2dce071d9787beff1c334c63)
### Changed
- trakt API - Made actors attribute optional


## 2.0.16 (2016-05-09)
[all commits](https://github.com/Flexget/Flexget/compare/99a779e57e00247c3d21ddf737956ae419fd7dc8...066dd7fedba43031f3fbce61b534e0cc472149ab)
### Fixed
- tvmaze_api - Check if series has image attribute. Closes [#1153](https://github.com/Flexget/Flexget/issues/1153)


## 2.0.15 (2016-05-09)
[all commits](https://github.com/Flexget/Flexget/compare/2685c733fdca05032621d8ed49efae2967ae0608...99a779e57e00247c3d21ddf737956ae419fd7dc8)
### Fixed
- only try to use device authorization when called from cli


## 2.0.14 (2016-05-06)
[all commits](https://github.com/Flexget/Flexget/compare/8cb1d9a725eb1d1bdddd499a6061609d1d7e737e...2685c733fdca05032621d8ed49efae2967ae0608)

## 2.0.13 (2016-05-06)
[all commits](https://github.com/Flexget/Flexget/compare/28e712db5aaa8361288ff18557a51c8080df4eb7...8cb1d9a725eb1d1bdddd499a6061609d1d7e737e)

## 2.0.12 (2016-05-05)
[all commits](https://github.com/Flexget/Flexget/compare/6c9901d26b8f59c3535e150f92e4497cabfa56b0...28e712db5aaa8361288ff18557a51c8080df4eb7)
### Fixed
- trakt_lookup API - Fixed API doc for trakt
- trakt_lookup API - Fixed correct date and time object conversions
- movie list - Check for missing movie name before trying to find entry


## 2.0.11 (2016-05-04)
[all commits](https://github.com/Flexget/Flexget/compare/0efcabd42caef081194bc2fe448fb283462806b9...6c9901d26b8f59c3535e150f92e4497cabfa56b0)
### Fixed
- - execute/inject API - Actually pass the options for execution now. Fixed [#1125](https://github.com/Flexget/Flexget/issues/1125), Fixed [#1132](https://github.com/Flexget/Flexget/issues/1132)
- tvmaze API - Remove usage of actors property
- movie list - Fix crash due to incorrect movie name setting and fixed matching via entry IDs

### Changed
- [subliminal] Add option to save to another directory


## 2.0.10 (2016-05-04)
[all commits](https://github.com/Flexget/Flexget/compare/f4de533b15627d2d8a84e6ff2f227ef6889c0115...0efcabd42caef081194bc2fe448fb283462806b9)
### Fixed
- movie_list - titles are now compared in lower case


## 2.0.9 (2016-05-02)
[all commits](https://github.com/Flexget/Flexget/compare/6c356e12758c2121a4f4fb5d9eaeb44fdb9cebbc...f4de533b15627d2d8a84e6ff2f227ef6889c0115)
### Fixed
- Movie List CLI - Added identifier  type validation. Closed [#1116](https://github.com/Flexget/Flexget/issues/1116)
- use native_str_to_text to ensure text fixs [#1097](https://github.com/Flexget/Flexget/issues/1097)


## 2.0.8 (2016-04-29)
[all commits](https://github.com/Flexget/Flexget/compare/94d7e76bbb50e1611e542969f3ed8f0fcbdc6d6d...6c356e12758c2121a4f4fb5d9eaeb44fdb9cebbc)

## 2.0.7 (2016-04-28)
[all commits](https://github.com/Flexget/Flexget/compare/02152ed46ed9dacd6359851e3db54c3b1693403f...94d7e76bbb50e1611e542969f3ed8f0fcbdc6d6d)

## 2.0.6 (2016-04-27)
[all commits](https://github.com/Flexget/Flexget/compare/a06b3d38873db2555143aadeb8931f36586c83af...02152ed46ed9dacd6359851e3db54c3b1693403f)
### Fixed
- Fix crash with sabnzbd plugin on 2.0+ Fix [#1099](https://github.com/Flexget/Flexget/issues/1099)
- Error reporting and fix. Fix [#1099](https://github.com/Flexget/Flexget/issues/1099)


## 2.0.5 (2016-04-26)
[all commits](https://github.com/Flexget/Flexget/compare/f4dba25f09c351f5411b9e28bafac432a1a43fa1...a06b3d38873db2555143aadeb8931f36586c83af)
