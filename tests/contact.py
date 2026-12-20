from playwright.sync_api import expect



def test_write_name(page):
    page.goto("http://localhost/playwright-learning/contact.php")
    sender_field = page.locator("#sender")
    sender_field.fill("bartosz")

    expect(sender_field).to_have_value("bartosz")

    expect(sender_field).to_have_value("bartosz")

def test_email_write(page):
    page.goto("http://localhost/playwright-learning/contact.php")
    email_field = page.locator("#sender-mail")
    email_field.fill("bartosz@example.com")
    expect(email_field).to_have_value("bartosz@example.com")

def test_choice_question(page):
    page.goto("http://localhost/playwright-learning/contact.php")
    topic_select = page.get_by_label("Temat wiadomości")
    topic_select.select_option("problem")
    expect(topic_select).to_have_value("problem")

def test_message_question(page):
    page.goto("http://localhost/playwright-learning/contact.php")
    message_field = page.get_by_label("Treść wiadomości")
    message_field.fill("textarea")

def test_send_email(page):
    page.goto("http://localhost/playwright-learning/contact.php")
    sender_field = page.locator("#sender")
    sender_field.fill("bartosz")
    email_field = page.locator("#sender-mail")
    email_field.fill("bartosz@example.com")
    topic_select = page.get_by_label("Temat wiadomości")
    topic_select.select_option("problem")
    message_field = page.get_by_label("Treść wiadomości")
    message_field.fill("textareatextarea")
    button = page.get_by_role("button", name="Wyślij wiadomość")
    button.click()
    notice = page.locator("div.notice.success")
    expect(notice).to_be_visible()
    expect(notice).to_have_text("Nie udało się wysłać wiadomości")