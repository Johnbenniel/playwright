from playwright.sync_api import Page

class PracticePage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_course_list(self):
        self.page.wait_for_selector("._rightColumn_14jtp_421", timeout=5000)

    def get_course_list(self):
        return self.page.locator("span._topics_14jtp_480").all_text_contents()

    def click_next_until_other_practice(self):
        while not self.page.locator("button[data-tab='other-practice']").is_visible():
            self.page.locator("button._next_16mmx_134").click()
            self.page.wait_for_timeout(2000)