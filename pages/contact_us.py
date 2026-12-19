class contact_us:
    def __init__(self, page):
        self.page = page

        # Contact Us
        #Contact
        self.ContactUs = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
        self.Name = page.locator('(//input[@name="name"])[2]')
        self.Email = page.locator('(//input[@name="email"])[2]')
        self.SendOtp = page.locator('(//button[text()="Send OTP"])[2]')
        self.EnterOtp = page.locator('(//input[@name="otp"])[2]')
        self.Company = page.locator('(//input[@name="company"])[2]')
        self.Service = page.locator('(//select[@name="service"])[2]')
        self.Phone = page.locator('(//input[@name="phone"])[2]')
        self.Message = page.locator('(//textarea[@name="message"])[2]')
        self.Submit = page.locator('//input[@name="contact"]')

    def fill_contact_form(self):
        self.ContactUs.click()
        self.page.wait_for_load_state("load")

        self.Name.fill("Saleha")
        self.Email.fill("saleha.afsari@gmail.com")
        self.SendOtp.click()
        self.EnterOtp.fill("1234")
        self.Company.fill("Uncodemy Company")
        self.Service.select_option("Web Development")
        self.Phone.fill("9884956378")
        self.Message.fill("It's weekend")
        self.page.wait_for_timeout(5000)

#####
