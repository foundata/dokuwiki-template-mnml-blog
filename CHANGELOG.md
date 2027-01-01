# Changelog

<!--
SPDX-FileCopyrightText: foundata GmbH <https://foundata.com>
SPDX-License-Identifier: GPL-2.0-only
-->

Notable, user-facing changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Releases use the DokuWiki date format (`YYYY-MM-DD`).


## [Unreleased]

### Changed

- The example sidebar now uses "Sitemap". Thanks to
  [araname](https://github.com/foundata/dokuwiki-template-mnml-blog/pull/1)
  for this change and the updated Korean labels for search, new posts and
  printing.

### Fixed

- BlogTNG displays post titles, comment counts and recent comment links again.
  Merge the updated [layout files](./blogtng-tpl/) into your existing BlogTNG
  layout separately.
- Search works with header navigation disabled.
- The table of contents appears again on articles.
- Footer links work with interactive plugins such as Bookcreator.
- Template assets load on Apache 2.4 without `mod_access_compat`.
