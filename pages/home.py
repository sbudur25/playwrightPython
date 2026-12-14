import allure
from playwright.sync_api import Page, expect

class Homepage:

    def __init__(self,page):
        self.searchBox=page.get_by_role("searchbox",name="Search Amazon.in")
        self.goBtn=page.get_by_role("button", name="Go", exact=True)
        self.amazonLogo=expect(page.get_by_role("link", name="Amazon", exact=True))
        self.itemsInTheCart=expect(page.get_by_role("link", name="items in cart"))

    @allure.step("Fill the data in search Box")     #with this step pytest will read and report this in allure
    def fillTheDataInSearchBox(self):
        self.searchBox.fill("iphone")


    def clickGoBtn(self):
        self.goBtn.click()


    def assertAmazonLogo(self):
        self.amazonLogo.to_be_visible()


    def assertSearchBox(self):
        self.searchBox.to_be_visible()


    def assertItemsInTheCart(self):
        self.itemsInTheCart.to_be_visible()