from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to the dashboard
        page.goto("http://localhost:5173")

        # Wait for data to load
        try:
            page.wait_for_selector(".kpi-grid", timeout=10000)
            print("KPI grid loaded")

            # Wait for charts
            page.wait_for_selector(".charts-grid", timeout=10000)
            print("Charts grid loaded")

            # Wait for insights
            page.wait_for_selector(".insights-section", timeout=10000)
            print("Insights section loaded")

            # Take a full page screenshot
            page.screenshot(path="verification/dashboard.png", full_page=True)
            print("Screenshot saved to verification/dashboard.png")

        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="verification/error.png")

        browser.close()

if __name__ == "__main__":
    run()
