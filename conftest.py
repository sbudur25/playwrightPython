import pytest
from playwright.sync_api import Page
from pages.home import Homepage
from pages.results import ResultsPage
import allure


@pytest.fixture()
def applicationNavigation(page: Page):
    page.goto("https://www.amazon.com/")




@pytest.fixture()
def homePageobject(page):
    homeObj=Homepage(page)
    return homeObj

@pytest.fixture()
def resultsPageobject(page):
     resultsObj=ResultsPage(page)
     return resultsObj


@pytest.hookimpl(hookwrapper=True)  #hookwrapper is holding the code together./consolidating the result and sharing
def pytest_runtest_makereport(item):
    outcome = yield #it will be in dictionary format
    status=outcome.get_result()
    if status.failed:
        page=item.funcargs.get("page")

        if page:
            screenshot=page.screenshot()
            allure.attach(
                screenshot,
                name="Error screen",
                attachment_type=allure.attachment_type.PNG)
