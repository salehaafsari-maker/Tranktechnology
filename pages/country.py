class country:
    def __init__(self, page):
        self.page = page

        # Country
        self.countrySelector = page.locator('//select[@id="countrySelector"]')
        self.India = page.locator('//select[@id="countrySelector"]/option[text()="India"]')
        self.USA = page.locator('//select[@id="countrySelector"]/option[text()="USA"]')
        self.UAE = page.locator('//select[@id="countrySelector"]/option[text()="UAE"]')

        self.countries = ["India", "USA", "UAE"]

    def country_options_selecting(self):
        for country in self.countries:
            self.countrySelector.click()
            self.countrySelector.select_option(label=country)
            self.page.wait_for_load_state("load")
            self.page.wait_for_timeout(1000)