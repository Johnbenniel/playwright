from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def goto_login(self):
        self.page.goto("https://www.codechef.com/login?destination=/")

    def login(self, username: str, password: str):
        self.page.locator("#edit-name").fill(username)
        self.page.locator("#edit-pass").fill(password)
        self.page.get_by_role("button", name="Login").click()