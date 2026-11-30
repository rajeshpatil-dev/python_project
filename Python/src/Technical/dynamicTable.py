from playwright.sync_api import Page, expect


def test_dynamic_table(page: Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    table = page.locator("table.table tbody")

    rows = table.locator("tr").all()
    memory_usage = ""

    for row in rows:
        processor_name = row.locator("td").nth(0).inner_text()
        if processor_name == "Chrome":
            memory_usage = row.locator("td:has-text('%')").inner_text()
            print(f"Chrome memory usage: {memory_usage}", flush=True)
            break

    expect(page.locator("#Chrome cpu")).to_contain_text(memory_usage)
