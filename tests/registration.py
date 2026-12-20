from playwright.sync_api import expect

def test_registration_visbility(page):
    page.goto("http://localhost/playwright-learning/register.php")

    name_field = page.get_by_label("Imię i nazwisko")
    email_field = page.get_by_label("Adres e-mail")
    password_field = page.get_by_label("Hasło")
    city_select = page.get_by_label("Miasto")

    expect(name_field).to_be_visible()
    expect(email_field).to_be_visible()
    expect(password_field).to_be_visible()
    expect(city_select).to_be_visible()

def test_fill_name_email_radio_and_city(page):
    page.goto("http://localhost/playwright-learning/register.php")

    name_field = page.get_by_label("Imię i nazwisko")
    email_field = page.get_by_label("Adres e-mail")
    radio_student = page.get_by_role("radio", name="Uczeń")
    city_select = page.get_by_label("Miasto")

    name_field.fill("Bartosz Kowalski")
    email_field.fill("bartosz@example.com")
    radio_student.check()
    city_select.select_option(label="Wrocław")