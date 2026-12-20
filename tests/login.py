from playwright.sync_api import expect

def test_login_name(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login = page.locator('input[name="user_login"]')
    expect(login).to_be_visible()
    login.fill("student")
    expect(login).to_have_value("student")
    password = page.locator('input[name="user_password"]')
    expect(password).to_be_visible()
    password.fill("Password123")
    expect(password).to_have_value("Password123")

def test_wrong_login(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login = page.locator('input[name="user_login"]')
    expect(login).to_be_visible()
    login.fill("student")
    password = page.locator('input[name="user_password"]')
    password.fill("Password12345")
    page.get_by_role("button", name="Zaloguj").click()
    error = page.get_by_role("alert")
    expect(error).to_have_text("Nieprawidłowy login lub hasło")





    