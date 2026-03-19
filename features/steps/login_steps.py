from behave import given, when, then
from pages.login_page import LoginPage

@given('użytkownik jest na stronie logowania')
def step_impl(context):
    context.login_page = LoginPage(context.page)
    context.login_page.open()

@when('wpisze poprawne dane')
def step_impl(context):
    context.login_page.login("tomsmith", "SuperSecretPassword!")

@then('zobaczy dashboard')
def step_impl(context):
    assert context.login_page.is_dashboard_visible()