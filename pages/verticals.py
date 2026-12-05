class verticals:
    def __init__(self,page):
        self.page = page
        
        #Verticals
        self.vr = page.locator('(//a[text()="Verticals"])[1]')

        #Trading
        self.tr = page.locator('//li[@data-id="trading"]')

        self.Stock_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="Stock Trading"]')
        self.Algo_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="Algo Trading"]')
        self.Paper_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="Paper Trading"]')
        self.Custom_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="Custom Trading"]')
        self.CFD_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="CFD Trading"]')
        self.Web_Portal_Trading = page.locator('//div[@id="trading"]//a[normalize-space()="Web Portal Trading"]')
        self.Trading_App = page.locator('//div[@id="trading"]//a[contains(normalize-space(.), "Trading App")]')

        self.trading = [self.Stock_Trading, self.Algo_Trading, self.Paper_Trading, self.Custom_Trading, self.CFD_Trading, self.Web_Portal_Trading, self.Trading_App]

        #Retail and Ecommerce
        self.retailEcommerce = page.locator('//li[@data-id="retailEcommerce"]')

        self.ecommerce_web_development = page.locator('//div[@id="retailEcommerce"]//a[normalize-space()="eCommerce Website Development"]')
        self.eCommerce_App_Development = page.locator('//div[@id="retailEcommerce"]//a[normalize-space()="eCommerce App Development"]')

        self.retail = [self.ecommerce_web_development, self.eCommerce_App_Development]

        #Healthcare
        self.healthcare = page.locator('//li[@data-id="healthcare"]')

        self.diet_and_nutrition = page.locator('//div[@id="healthcare"]//a[normalize-space()="Diet & Nutritions"]')
        self.Health_tracking_App = page.locator('//div[@id="healthcare"]//a[normalize-space()="Health tracking App"]')

        self.health = [self.diet_and_nutrition, self.Health_tracking_App]
        
        # Fintech
        self.fintech = page.locator('//li[@data-id="fintech"]')

        self.Pos_Software_Development = page.locator('//div[@id="fintech"]//a[normalize-space()="Pos Software Development"]')
        self.Crypto = page.locator('//div[@id="fintech"]//a[normalize-space()="Crypto"]')

        self.fintech_options = [self.Pos_Software_Development, self.Crypto]

        # Custom App
        self.customApp = page.locator('//li[@data-id="customApp"]')

        self.Desktop_App_Development = page.locator('//div[@id="customApp"]//a[normalize-space()="Desktop App Development"]')
        self.CRM_Development = page.locator('//div[@id="customApp"]//a[normalize-space()="CRM Development"]')
        self.HRM_Development = page.locator('//div[@id="customApp"]//a[normalize-space()="HRM Development"]')
        self.ERP_App_Development = page.locator('//div[@id="customApp"]//a[normalize-space()="ERP App Development"]')
        self.Travel = page.locator('//div[@id="customApp"]//a[normalize-space()="Travel"]')
        self.E_Learning = page.locator('//div[@id="customApp"]//a[normalize-space()="E-Learning"]')
        self.Dating_App_Development = page.locator('//div[@id="customApp"]//a[normalize-space()="Dating App Development"]')
        self.Real_Estate = page.locator('//div[@id="customApp"]//a[normalize-space()="Real Estate"]')

        self.custom_app = [self.Desktop_App_Development, self.CRM_Development, self.HRM_Development, self.ERP_App_Development, self.Travel, self.E_Learning, self.Dating_App_Development, self.Real_Estate]
        
    def trading_options_clicking(self):
        for i in self.trading:
            self.vr.hover()
            self.tr.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            
    def retail_options_clicking(self):
        for i in self.retail:
            self.vr.hover()
            self.retailEcommerce.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            
    def healthcare_options_clicking(self):
        for i in self.health:
                self.vr.hover()
                self.healthcare.hover()
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
                
    def fintech_options_clicking(self):
        for i in self.fintech_options:
            self.vr.hover()
            self.fintech.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def custom_app_options_clicking(self):
        for i in self.custom_app:
            self.vr.hover()
            self.customApp.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            
            
