
from playwright.sync_api import sync_playwright, TimeoutError
from datetime import datetime
import os


def get_live_score():

    # Create screenshot folder
    os.makedirs("screenshots", exist_ok=True)

    screenshot_path = (
        f"screenshots/cricbuzz_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    )

    with sync_playwright() as p:

        browser = None

        try:
            print("Launching Google Chrome in Guest Mode...")

            # Launch installed Google Chrome
            browser = p.chromium.launch(
                headless=False,
                channel="chrome",
                args=["--guest"]
            )

            # Create isolated browser context
            context = browser.new_context()

            page = context.new_page()

            print("Opening Cricbuzz...")

            page.goto(
                "https://www.cricbuzz.com/cricket-match/live-scores",
                wait_until="domcontentloaded",
                timeout=60000
            )

            print("Waiting for live cricket scores...")

            # Wait for live score element
            score_locator = page.locator(
                ".cb-lv-scrs-col"
            ).first

            score_locator.wait_for(
                state="visible",
                timeout=20000
            )

            # Extract score
            score = score_locator.inner_text()

            if score.strip():

                print("\n========== LIVE CRICKET SCORE ==========")
                print(score)
                print("========================================")

            else:
                print("No live match score available.")

            # Save screenshot
            page.screenshot(
                path=screenshot_path,
                full_page=True
            )

            print("\nScreenshot saved successfully!")
            print("Location:", screenshot_path)

        except TimeoutError:

            print("\nNo live match score found within 20 seconds.")

            if browser:
                page.screenshot(
                    path=screenshot_path,
                    full_page=True
                )

                print("Screenshot saved for verification:", screenshot_path)

        except Exception as error:

            print("\nAutomation failed!")
            print("Error:", error)

        finally:

            if browser:
                browser.close()

            print("\nBrowser closed.")


if __name__ == "__main__":
    get_live_score()
