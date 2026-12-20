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
