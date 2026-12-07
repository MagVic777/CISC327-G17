import pytest
playwright_sync = pytest.importorskip("playwright.sync_api")
expect = playwright_sync.expect
BASE_URL = "http://127.0.0.1:5000"

def test_E2E_V1_add_equipment_successfully(page):
    """A user can add equipment and see it in the equipment list."""
    page.goto(f"{BASE_URL}/")
    page.get_by_role("link", name="Equipment", exact=True).click()

    page.get_by_label("Name").fill("Ski Poles")
    page.get_by_label("Category").fill("Skiing Equipment")
    page.get_by_label("Total Units").fill("2")
    page.get_by_role("button", name="Add Equipment").click()

    row = page.get_by_role("row").filter(has_text="Ski Poles")
    expect(row).to_be_visible()
    expect(row).to_contain_text("Skiing Equipment")
    expect(row).to_contain_text("2")


def test_E2E_V2_equipment_rejects_zero_total_units(page):
    """The equipment form rejects a total-units value below its minimum."""
    page.goto(f"{BASE_URL}/")
    page.get_by_role("link", name="Equipment", exact=True).click()

    name = "Invalid Equipment Test"
    page.get_by_label("Name").fill(name)
    page.get_by_label("Category").fill("Boundary Test")
    page.get_by_label("Total Units").fill("0")

    total_units = page.get_by_label("Total Units")
    expect(total_units).to_have_value("0")
    assert total_units.evaluate("element => element.validity.rangeUnderflow")

    # Submitting an invalid HTML form should leave the user on the form and
    # should not add the item to the visible equipment list.
    page.get_by_role("button", name="Add Equipment").click()
    expect(page).to_have_url(f"{BASE_URL}/ui/equipment")
    expect(page.get_by_role("row").filter(has_text=name)).to_have_count(0)
