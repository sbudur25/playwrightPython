import allure
from playwright.sync_api import Page, expect

class Homepage:

    def __init__(self,page):
        self.searchBox=page.get_by_role("searchbox",name="Search Amazon")
        self.goBtn=page.get_by_role("button", name="Go", exact=True)
        self.amazonLogo=page.get_by_role("link", name="Amazon", exact=True)
        self.itemsInTheCart=page.get_by_role("link", name="items in cart")

    @allure.step("Fill the data in search Box")     #with this step pytest will read and report this in allure
    def fillTheDataInSearchBox(self,product):
        self.searchBox.fill(product)


    def clickGoBtn(self):
        self.goBtn.click()


    def assertAmazonLogo(self):
        expect(self.amazonLogo).to_be_visible(timeout=45000)


    def assertSearchBox(self):
        expect(self.searchBox).to_be_visible(timeout=45000)


    def assertItemsInTheCart(self):
        expect(self.itemsInTheCart).to_be_visible(timeout=45000)