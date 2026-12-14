import pytest
from playwright.sync_api import Page


@pytest.fixture()
def applicationNavigation(page: Page):
    page.goto("https://www.amazon.com/")
    