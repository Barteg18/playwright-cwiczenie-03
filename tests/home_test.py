from playwright.sync_api import expect

def test_home_page_opens(page):
    page.goto("http://localhost/playwright-learning/")

    assert page.title() != ""


def test_login_page_opens(page):
    page.goto("http://localhost/playwright-learning/login.php")

    expect(page).to_have_url("http://localhost/playwright-learning/login.php")
    expect(page.get_by_role("heading", name="Logowanie")).to_be_visible()


def test_home_page_title(page):
    page.goto("http://localhost/playwright-learning/")

    assert page.title() == "Strona główna | WebTest Lab"

def test_login_page_url(page):
    page.goto("http://localhost/playwright-learning/login.php")

    assert "login.php" in page.url

def test_open_login_page(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Logowanie").click()

    assert "login.php" in page.url

def test_home_page_has_main_heading(page):
    page.goto("http://localhost/playwright-learning/")

    heading = page.get_by_role("heading", name="Testuj. Sprawdzaj. Znajduj błędy.")
    expect(heading).to_be_visible()

def test_login_field_is_visible(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.get_by_label("Login")
    expect(login_field).to_be_visible()

def test_home_page_intro_is_visible(page):
    page.goto("http://localhost/playwright-learning/")

    intro = page.get_by_text("Witaj w WebTest Lab")
    expect(intro).to_be_visible()

def test_login_placeholder(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.get_by_placeholder("Wpisz login")
    expect(login_field).to_be_visible()

def test_login_input_is_visible(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.get_by_placeholder("Wpisz login")
    expect(login_field).to_be_visible()

def test_login_button_with_empty_form(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.get_by_label("Login")

    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text("Podaj login")).to_be_visible()
    expect(login_field).to_be_visible()

def test_fill_login_field(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.get_by_label("Login")
    login_field.fill("student")

    expect(login_field).to_have_value("student")

def test_login_with_valid_credentials(page):
    page.goto("http://localhost/playwright-learning/login.php")

    page.locator('input[name="user_login"]').fill("student")
    page.locator('input[name="user_password"]').fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page).to_have_url("http://localhost/playwright-learning/panel.php")


def test_registration_checkbox(page):
    page.goto("http://localhost/playwright-learning/register.php")

    checkbox = page.locator('input[type="checkbox"]').first

    checkbox.check()
    expect(checkbox).to_be_checked()

    checkbox.uncheck()
    expect(checkbox).not_to_be_checked()


def test_registration_radio_option(page):
    page.goto("http://localhost/playwright-learning/register.php")

    radio = page.locator('input[type="radio"]').first
    radio.check()

    expect(radio).to_be_checked()


def test_select_option(page):
    page.goto("http://localhost/playwright-learning/register.php")

    city = page.locator('select[name="city_code"]')
    city.select_option("wroclaw")

    expect(city).to_have_value("wroclaw")

def test_login_redirects_to_panel(page):
    page.goto("http://localhost/playwright-learning/login.php")

    page.locator('input[name="user_login"]').fill("student")
    page.locator('input[name="password"]').fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page).to_have_url("http://localhost/playwright-learning/panel.php")


def test_empty_login_is_blocked_by_required_field(page):
    page.goto("http://localhost/playwright-learning/login.php")

    login_field = page.locator('input[name="user_login"]')
    page.get_by_role("button", name="Zaloguj").click()
    login_field.focus()
    expect(login_field).to_be_focused()