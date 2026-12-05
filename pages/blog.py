class blog:
    def __init__(self, page):
        self.page = page

        # Blog
        self.Blog = page.locator('(//a[text()="Blog"])[1]')
        self.app_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
        self.ai = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"])[1]')
        self.content_marketing = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"])[1]')
        self.crm_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"])[1]')
        self.digital_marketing = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"])[1]')
        self.ecom_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')
        self.email_marketing = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])[1]')
        self.graphic_design = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')
        self.software_it = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])[1]')
        self.software_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])[1]')
        self.uiux_design = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')
        self.web_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')

        self.blogl = [self.app_dev, self.ai, self.content_marketing, self.crm_dev, self.digital_marketing, self.ecom_dev, self.email_marketing, self.graphic_design, self.software_it, self.software_dev, self.uiux_design, self.web_dev]

    def blog_options_clicking(self):
        for i in self.blogl:
            self.Blog.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back(wait_until="load")