from playwright.sync_api import Page

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page

    def hover_user_menu(self):
        self.page.locator('//*[@id="root"]/div/header/div/div[1]/div[2]/div/div/div/span').hover()

    def click_practice_link(self):
        self.page.locator('//*[@id="root"]/div/header/div/div[1]/div[2]/div/div/a[1]/span').click()