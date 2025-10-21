
import os
import time
from playwright.sync_api import sync_playwright, expect

def run_verification():
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_to_upload = os.path.join(current_dir, "../../sample_data.csv")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            page.goto("http://localhost:8501", timeout=60000)
            time.sleep(10)

            page.wait_for_selector("aside[data-testid='stSidebar']", timeout=30000)
            page.get_by_label("Enter your API Key").fill("DUMMY_KEY_FOR_TEST")
            page.get_by_role("button", name="Configure API").click()

            expect(page.locator("div[data-testid='stAlert']").first).to_contain_text(
                "API configured successfully!", timeout=15000
            )

            file_chooser_selector = "input[type='file']"
            page.wait_for_selector(file_chooser_selector, timeout=10000)
            page.set_input_files(file_chooser_selector, file_to_upload)

            assistant_message_selector = "div[data-testid='stChatMessage']:has-text('assistant')"
            page.wait_for_selector(assistant_message_selector, timeout=60000)

            assistant_message = page.locator(assistant_message_selector).first
            expect(assistant_message).to_contain_text("The dataset appears to be TIDY")
            expect(assistant_message).to_contain_text("I have checked for missing values")

            screenshot_path = "jules-scratch/verification/final_verification.png"
            page.screenshot(path=screenshot_path)

            print(f"✅ Verification successful! Screenshot saved to {screenshot_path}")

        except Exception as e:
            print(f"❌ Verification failed: {e}")
            page.screenshot(path="jules-scratch/verification/verification_failed.png")

        finally:
            browser.close()

if __name__ == "__main__":
    run_verification()
