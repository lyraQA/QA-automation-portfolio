from playwright.sync_api import expect, sync_playwright

def test_standard_user_can_complete_checkout():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("https://www.saucedemo.com/")
            page.locator('[data-test="username"]').fill("standard_user")
            page.locator('[data-test="password"]').fill("secret_sauce")
            page.locator('[data-test="login-button"]').click()

            expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
            expect(page.get_by_text("Products",exact=True)).to_be_visible()

            page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
            page.locator('[data-test="shopping-cart-link"]').click()

            expect(page).to_have_url("https://www.saucedemo.com/cart.html")
            expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()

            page.locator('[data-test="checkout"]').click()
            expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

            page.locator('[data-test="firstName"]').fill("user")
            page.locator('[data-test="lastName"]').fill("test")
            page.locator('[data-test="postalCode"]').fill("28901")
            page.locator('[data-test="continue"]').click()
            expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
            expect(page.get_by_text("Sauce Labs Backpack",exact=True)).to_be_visible()

            page.locator('[data-test="finish"]').click()
            expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
            expect(page.get_by_text("Thank you for your order!",exact=True)).to_be_visible()

        finally:
            browser.close()

def test_cannot_continue_checkout_without_postal_code():
    with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                page = browser.new_page()
                page.goto("https://www.saucedemo.com/")
                page.locator('[data-test="username"]').fill("standard_user")
                page.locator('[data-test="password"]').fill("secret_sauce")
                page.locator('[data-test="login-button"]').click()
    
                expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
                expect(page.get_by_text("Products",exact=True)).to_be_visible()
    
                page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
                page.locator('[data-test="shopping-cart-link"]').click()
    
                expect(page).to_have_url("https://www.saucedemo.com/cart.html")
                expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()
    
                page.locator('[data-test="checkout"]').click()
                expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    
                page.locator('[data-test="firstName"]').fill("user")
                page.locator('[data-test="lastName"]').fill("test")
                page.locator('[data-test="postalCode"]').fill("")
                page.locator('[data-test="continue"]').click()
                expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
                expect_error="Error: Postal Code is required"
                expect(page.get_by_text(expect_error,exact=True)).to_be_visible()
    
    
            finally:
                browser.close()


