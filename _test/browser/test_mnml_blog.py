# SPDX-FileCopyrightText: foundata GmbH <https://foundata.com>
# SPDX-License-Identifier: GPL-2.0-only
"""Browser regression tests for the mnml-blog template's sidebar and footer."""

import re

from playwright.sync_api import Page, expect


def test_sidebar_makes_room_for_the_media_manager(page: Page) -> None:
    page.goto("/demo:start")
    sidebar = page.locator("#tmpl_sidebar")
    expect(sidebar.locator("input[name='q']")).to_be_visible()

    page.goto("/demo:start?do=media")
    expect(page.locator("#mediamanager__page")).to_be_visible()
    expect(sidebar).to_be_hidden()


def test_guest_footer_offers_only_usable_actions(page: Page) -> None:
    page.goto("/demo:start")
    tools = page.locator("#tmpl_footer_actlinksright")
    expect(tools).to_be_visible()
    expect(tools.locator(".edit, .source, .media")).to_have_count(0)

    tools.locator(".revs a").click()
    expect(page).to_have_url(re.compile(r"[?&]do=revisions\b"))

    tools.locator(".login a").click()
    expect(page.locator("#dw__login")).to_be_visible()
