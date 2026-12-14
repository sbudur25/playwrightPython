import pytest
from playwright.sync_api import Page, expect
from home.pages import Homepage

@pytest.mark.smoke
def test_homeUI(page: Page):        
    page.goto("https://www.amazon.com/")
    page.wait_for_timeout(5000)
    expect(page).to_have_title("Amazon.com. Spend less. Smile more.")


def test_validateHomeScreenElements(page: Page, applicationNavigation):
    #page=applicationNavigation
    HomePageObj=Homepage(page)
    HomePageObj.assertAmazonLogo()
    HomePageObj.assertSearchBox()
    HomePageObj.assertItemsInTheCart()
    








'''
Notes:
Page is the in built playwright datatype for page fixture. The datatype always start with capital letter
Playwright has its own datatypes:
1. Page
2. Context
3. Browser
4. Request
5. Playwright

The pytest.ini should be inside the project folder 
'''