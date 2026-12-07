import uuid
import pytest

playwright_sync = pytest.importorskip("playwright.sync_api")
Page = playwright_sync.Page
expect = playwright_sync.expect

BASE_URL = "http://127.0.0.1:5000"


def _open_renters_ui(page: Page) -> None:
    page.goto(f"{BASE_URL}/")
    page.get_by_role("link", name="Renters", exact=True).click()
    expect(page.get_by_role("button", name="Add Renter")).to_be_visible()


def test_create_renter_success_e2e(page: Page):
    unique = uuid.uuid4().hex[:6]
    renter_name = f"Jordan Taylor {unique}"
    renter_email = f"jordan.{unique}@example.com"

    _open_renters_ui(page)
    page.get_by_label("Name").fill(renter_name)
    page.get_by_label("Email").fill(renter_email)
    page.get_by_role("button", name="Add Renter").click()

    expect(page.locator("body")).to_contain_text(renter_name)
    expect(page.locator("body")).to_contain_text(renter_email)


def test_create_renter_missing_fields_e2e(page: Page):
    _open_renters_ui(page)
    before_text = page.locator("body").inner_text()

    page.get_by_label("Name").fill("")
    page.get_by_label("Email").fill("")
    page.get_by_role("button", name="Add Renter").click()

    name_valid = page.get_by_label("Name").evaluate("el => el.checkValidity()")
    email_valid = page.get_by_label("Email").evaluate("el => el.checkValidity()")
    body_lower = page.locator("body").inner_text().lower()

    assert (not name_valid) or (not email_valid) or ("error" in body_lower) or ("required" in body_lower)
    assert page.locator("body").inner_text() == before_text or ("error" in body_lower)