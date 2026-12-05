class portfolio:
    def __init__(self, page):
        self.page = page
        self.portfolio_menu = page.locator('(//a[text()="Portfolio"])[1]')
        self.ics_homework = page.locator('(//a[@href="https://www.icshomework.in/"])[1]')
        self.wings_pharma = page.locator('(//a[@href="https://www.wingspharma.com/"])[1]')
        self.arena_animation = page.locator('(//a[@href="https://arenasonipat.com/"])[1]')
        self.home360 = page.locator('(//a[@href="https://home360stores.com/"])[1]')
        self.cords_cables = page.locator('(//a[@href="https://cordscable.tranktechnologies.com/"])[1]')

    def portfoliopageclick(self):
        self.portfolio_menu.click()
        self.page.wait_for_load_state(state="load")
        self.portfolioList = [self.ics_homework, self.wings_pharma, self.arena_animation,
                              self.home360, self.cords_cables]
        for project in self.portfolioList:
            with self.page.context.expect_page() as new_page_info:
                project.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            print(new_tab.url)
            new_tab.close()