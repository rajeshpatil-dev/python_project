from playwright.sync_api import Page, expect
import pytest


@pytest.mark.usefixtures("page")
def test_dynamic_table_assignment(page: Page):
    # Open the dynamic table assignment page.
    page.goto("https://testautomationpractice.blogspot.com/")

    # Locate the table body and collect its rows.
    table = page.locator("#taskTable > tbody")
    rows = table.locator("tr").all()

    headers = page.locator("#taskTable thead th").all_inner_texts()
    if not headers:
        headers = page.locator("#taskTable thead td").all_inner_texts()

    name_column = next(
        (index for index, header in enumerate(headers) if "Name" in header),
        0,
    )
    cpu_column = next(
        (index for index, header in enumerate(headers) if "CPU" in header),
        4,
    )
    memory_column = next(
        (index for index, header in enumerate(headers) if "Memory" in header),
        3,
    )
    network_column = next(
        (index for index, header in enumerate(headers) if "Network" in header),
        2,
    )
    disk_column = next(
        (index for index, header in enumerate(headers) if "Disk" in header),
        1,
    )

    # Initialize values used while reading the table.
    CPU_Load = ""
    Memory_Usage = ""
    Network_Speed = ""
    Disk_Space = ""
    Process = ""

    # Find the process values and read them by processor name.
    Chrome_Counter = 0
    Firefox_Counter = 0

    for counter, row in enumerate(rows, start=1):
        Process = row.locator("td").nth(name_column).inner_text()

        if Process == "Chrome":
            Chrome_Counter = counter
            CPU_Load = row.locator("td").nth(cpu_column).inner_text()
            print("Chrome Process CPU Load is ", CPU_Load)

            Network_Speed = row.locator("td").nth(network_column).inner_text()
            print("Chrome Network Speed is ", Network_Speed)

        elif Process == "Firefox":
            Firefox_Counter = counter
            Memory_Usage = row.locator("td").nth(memory_column).inner_text()
            print("Firefox Process Memory Usage is ", Memory_Usage)

            Disk_Space = row.locator("td").nth(disk_column).inner_text()
            print("Firefox Disk Space Usage is ", Disk_Space)
        else:
            print(
                "Value not match:",
                "Processor Name =", Process,
                "Counter =", counter,
            )

    # Verify the displayed Chrome CPU load matches the table value.
    try:
        expect(page.locator("strong.chrome-cpu")).to_contain_text(CPU_Load)
    except AssertionError:
        print("Value not match:", "Processor Name = Chrome", "Counter =", Chrome_Counter)
        raise

    # Verify the displayed Firefox memory matches the table value.
    try:
        expect(page.locator("strong.firefox-memory")).to_contain_text(Memory_Usage)
    except AssertionError:
        print("Value not match:", "Processor Name = Firefox", "Counter =", Firefox_Counter)
        raise

    # Verify the displayed Chrome network speed matches the table value.
    try:
        expect(page.locator("strong.chrome-network")).to_contain_text(Network_Speed)
    except AssertionError:
        print("Value not match:", "Processor Name = Chrome", "Counter =", Chrome_Counter)
        raise

    # Verify the displayed Firefox disk space matches the table value.
    try:
        expect(page.locator("strong.firefox-disk")).to_contain_text(Disk_Space)
    except AssertionError:
        print("Value not match:", "Processor Name = Firefox", "Counter =", Firefox_Counter)
        raise
    