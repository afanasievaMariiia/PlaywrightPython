'''Constructor --> define all page lpcartors whenever we create any object to this class LoginPage, constructor will be callled'''

from playwright.async_api import Page


class LoginPage:
    def __init__(self, page:Page):
        self.page = page
        self.username_textField = page.get_by_placeholder("Username")
        self.password_textField = page.get_by_placeholder("Password")
        self.login_button = page.get_by_text("Login")


    def login_to_application(self, username, password):
        self.username_textField.fill(username)
        self.password_textField.fill(password)
        self.login_button.click()


