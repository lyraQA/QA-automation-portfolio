from playwright.sync_api import expect, sync_playwright


def test_standard_user_can_log_in():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("https://www.saucedemo.com/")

            page.locator('[data-test="username"]').fill("standard_user")
            page.locator('[data-test="password"]').fill("secret_sauce")
            page.locator('[data-test="login-button"]').click()

            expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
            expect(page.get_by_text("Products", exact=True)).to_be_visible()
        finally:
            browser.close()

def test_standard_user_cannot_log_in_with_wrong_password():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("https://www.saucedemo.com/")
            page.locator('[data-test="username"]').fill("standard_user")
            page.locator('[data-test="password"]').fill("wrong_password")
            page.locator('[data-test="login-button"]').click()
            expect(page).to_have_url("https://www.saucedemo.com/")
            expect_error="Epic sadface: Username and password do not match any user in this service"
            expect(page.get_by_text(expect_error,exact=True)).to_be_visible()
        finally:
            browser.close()

def test_cannot_log_in_without_username():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("https://www.saucedemo.com/")
            page.locator('[data-test="username"]').fill("")
            page.locator('[data-test="password"]').fill("secret_sauce")
            page.locator('[data-test="login-button"]').click()
            expect(page).to_have_url("https://www.saucedemo.com/")
            expect_error="Epic sadface: Username is required"
            expect(page.get_by_text(expect_error,exact=True)).to_be_visible()
        finally:
            browser.close()



