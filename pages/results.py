from playwright.sync_api import sync_playwright
from playwright.sync_api import Page, expect


class ResultsPage:

        def __init__(self, page):
            self.resultsHeading=expect(page.get_by_role("heading", name="Results", exact=True))
            self.popularShoppingIdeas=expect(page.get_by_text("Popular Shopping Ideas"))
            self.eligibleForFreeShipping=expect(page.get_by_text("Eligible for Free Shipping"))
            self.brands=expect(page.get_by_role("group", name="Brands", exact=True))

        def assertResultsHeading(self):
            self.resultsHeading.to_be_visible()

        def assertPopularShoppingIdeas(self):
            self.popularShoppingIdeas.to_be_visible()


        def assertFreeShippingEligibility(self):
            self.eligibleForFreeShipping.to_be_visible()


        def assertBrands(self):
            self.brands.to_be_visible()
        