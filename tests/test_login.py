import pytest
import allure
from playwright.sync_api import expect
from pytest_check import check
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.practice_page import PracticePage

@allure.feature("User Authentication")
@allure.story("Login Functionality")
@pytest.mark.parametrize("username,password,expected_success", [
    ("johnbenniel2@gmail.com", "Stud@123", True),  # Valid credentials
    ("johnbenniel2@gmail.com", "wrongpass", False),  # Invalid password
])
def test_login(page, username, password, expected_success):
    allure.attach(f"Testing login with username: {username}", name="Test Data", attachment_type=allure.attachment_type.TEXT)
    
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    practice_page = PracticePage(page)

    with allure.step("Navigate to login page"):
        login_page.goto_login()
        check(page.title() == "CodeChef Login")

    with allure.step("Perform login"):
        login_page.login(username, password)

    if expected_success:
        with allure.step("Verify successful login and dashboard"):
            page.wait_for_timeout(5000)
            dashboard_page.hover_user_menu()
            page.wait_for_timeout(5000)

            practice_page.wait_for_course_list()
            course_list = practice_page.get_course_list()
            allure.attach(str(course_list), name="Course List", attachment_type=allure.attachment_type.JSON)
            print("Course_list ", course_list)
            check(len(course_list) > 0)

            dashboard_page.click_practice_link()
            page.wait_for_timeout(5000)

            practice_page.click_next_until_other_practice()
    else:
        with allure.step("Verify failed login"):
            page.wait_for_timeout(3000)
            error_locator = page.locator(".error-message")
            if error_locator.is_visible():
                error_text = error_locator.text_content()
                check("Invalid" in error_text or "incorrect" in error_text)
            else:
                check(page.title() == "CodeChef Login")  

