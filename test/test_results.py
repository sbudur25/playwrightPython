import pytest
from playwright.sync_api import Page, expect
from home.pages import Homepage
from results.page import ResultsPage

#Creating variables for respective locators
#Defining action methods(Common methods)

def test_validateNavigationToTheResultScreen(page: Page, applicationNavigation):
    HomePageObj=Homepage(page)
    HomePageObj.fillTheDataInSearchBox()
    HomePageObj.clickGoBtn()
    ResultsPageobj=ResultsPage()
    ResultsPageobj.assertResultsHeading()



def test_validateTheResultsSideBar(page: Page, applicationNavigation):
    HomePageObj=Homepage(page)
    HomePageObj.fillTheDataInSearchBox()
    HomePageObj.clickGoBtn()
    HomePageObj.assertPopularShoppingIdeas()
    HomePageObj.assertFreeShippingEligibility()
    HomePageObj.assertBrands()
    
    
