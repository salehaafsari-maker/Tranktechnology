class technologies:
    def __init__(self, page):
        self.page = page

        # Technologies
        self.tech_menu = page.locator('(//a[text()="Technologies"])[1]')

        # Ecommerce Development
        self.ecomm_tab = page.locator('//li[@data-id="ecomm"]')
        self.magento_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        self.opencart_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        self.codeigniter_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        self.wordpress_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        self.big_commerce = page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.shopify_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        self.cs_cart = page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        self.node_js = page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        self.nop_commerce = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.woo_commerce = page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        self.laravel_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        self.prestashop_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        self.drupal_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        self.wix_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        self.joomla_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        self.react_js = page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.express_js = page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')

        self.ecommerce = [self.magento_dev, self.opencart_dev, self.codeigniter_dev, self.wordpress_dev, self.big_commerce, self.shopify_dev, self.cs_cart, self.node_js, self.nop_commerce, self.woo_commerce, self.laravel_dev, self.prestashop_dev, self.drupal_dev, self.wix_dev, self.joomla_dev, self.react_js, self.express_js]

        # Mobile App
        self.mobile_app = page.locator('//li[@data-id="mobileApp"]')
        self.react_native = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.enterprise_mobile = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.xamarin_mobile = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.kotlin_app = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.flutter_app = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.ionic_app = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.swift_app = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.appointment_booking = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')

        self.mobile = [self.react_native, self.enterprise_mobile, self.xamarin_mobile, self.kotlin_app, self.flutter_app, self.ionic_app, self.swift_app, self.appointment_booking]

        # Artificial Intelligence
        self.ai = page.locator('//li[@data-id="aipage"]')
        self.artintell = page.locator('(//a[@href="https://www.tranktechnologies.com/artificial-intelligence-development-services-company-india"])[1]')

        self.artifi = [self.artintell]

    def ecommerce_options_clicking(self):
        for i in self.ecommerce:
            self.tech_menu.hover()
            self.ecomm_tab.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back(wait_until="load")

    def mobile_app_options_clicking(self):
        for i in self.mobile:
            self.tech_menu.hover()
            self.mobile_app.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back(wait_until="load")

    def ai_options_clicking(self):
        for i in self.artifi:
            self.tech_menu.hover()
            self.ai.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back(wait_until="load")