import pytest
from playwright.sync_api import Page, expect
from pages.home import Homepage
from pages.results import ResultsPage

#Creating variables for respective locators
#Defining action methods(Common methods)

def test_validateNavigationToTheResultScreen(page: Page, applicationNavigation, homePageobject, resultsPageobject):

    page.wait_for_timeout(45000)
    homePageobject.fillTheDataInSearchBox("Iphone")
    homePageobject.clickGoBtn()
    resultsPageobject.assertResultsHeading()



def test_validateTheResultsSideBar(page: Page, applicationNavigation, homePageobject, resultsPageobject):

    homePageobject.fillTheDataInSearchBox("Iphone")
    homePageobject.clickGoBtn()
    
    resultsPageobject.assertPopularShoppingIdeas()
    resultsPageobject.assertFreeShippingEligibility()
    resultsPageobject.assertBrands()
    
    
