
from playwright.sync_api import sync_playwright


def inspect_website(website_url: str):
    """
    Launch Chromium and inspect a website.
    Uses synchronous Playwright for Windows compatibility.
    """

    try:
        with sync_playwright() as playwright:

            browser = playwright.chromium.launch(
                headless=True
            )

            try:
                page = browser.new_page(
                    viewport={
                        "width": 1366,
                        "height": 768
                    }
                )

                response = page.goto(
                    website_url,
                    wait_until="domcontentloaded",
                    timeout=30000
                )

                page.wait_for_timeout(2000)

                page_title = page.title()
                page_url = page.url
                page_text = page.locator("body").inner_text(
                    timeout=10000
                )

                return {
                    "status": "success",
                    "website_url": page_url,
                    "page_title": page_title,
                    "http_status": (
                        response.status if response else None
                    ),
                    "page_text": page_text[:5000],
                    "message": "Website inspected successfully!"
                }

            finally:
                browser.close()

    except Exception as error:
        return {
            "status": "error",
            "website_url": website_url,
            "error_type": type(error).__name__,
            "error_details": repr(error),
            "message": str(error) or type(error).__name__
        }
