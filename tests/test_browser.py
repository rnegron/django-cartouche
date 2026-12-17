import pytest
from django.http import HttpResponse
from django.urls import include, path
from django.utils.translation import gettext, pgettext
from django.utils.translation.reloader import translation_file_changed

playwright = pytest.importorskip("playwright.sync_api")
pytestmark = pytest.mark.django_db(databases=[])


def index(request):
    label = gettext("No")
    return HttpResponse(f"""
        <html lang="es"><body>
          <p>{label}</p><p>Noviembre</p>
          <p translate="no">No</p>
          <p>{pgettext("noun", "Test")}</p><p>{pgettext("verb", "Test")}</p>
          <a href="#details"> {label} </a>
          <button>{gettext("Show preview")}</button>
          <input type="checkbox" id="opt"><label for="opt">{gettext("Subscribe")}</label>
          <label for="name">{gettext("Name")}</label><input id="name">
        </body></html>
    """)


urlpatterns = [path("", index), path("save/", include("cartouche.urls"))]


@pytest.fixture
def page(settings, tmp_path, live_server):
    settings.DEBUG = True
    settings.ROOT_URLCONF = __name__
    settings.LOCALE_PATHS = [tmp_path]
    catalog = tmp_path / "es/LC_MESSAGES/django.po"
    catalog.parent.mkdir(parents=True)
    catalog.write_text(
        'msgid ""\nmsgstr "Content-Type: text/plain; charset=UTF-8\\n"\n\nmsgid "No"\nmsgstr ""\n',
        encoding="utf-8",
    )

    with playwright.sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.goto(live_server.url)
        yield page
        browser.close()


def test_edit_updates_repeats_without_matching_substrings(page, tmp_path):
    expect = playwright.expect
    label = page.locator("p .cartouche")
    expect(label).to_have_text(["No"])
    label.fill("Nunca")
    label.press("Enter")
    expect(page.get_by_role("link")).to_have_text("Nunca")
    expect(page.get_by_role("status")).to_have_text("Translation saved")

    translation_file_changed(None, tmp_path / "es/LC_MESSAGES/django.mo")
    page.reload()
    expect(label).to_have_text("Nunca")
    url = page.url
    page.locator("a .cartouche").click()
    page.get_by_role("button", name="Open link").click()
    expect(page).to_have_url(url + "#details")


def test_failed_edit_restores_button_label(page):
    label = page.locator("button .cartouche")
    button = page.locator("body > button")
    edit = page.get_by_role("button", name="Edit text")
    button.press("F2")
    playwright.expect(edit).to_be_focused()
    page.keyboard.press("Tab")
    playwright.expect(
        page.locator(".cartouche-menu").get_by_role("button", name="Show preview")
    ).to_be_focused()
    page.keyboard.press("Escape")
    playwright.expect(button).to_be_focused()
    button.press("F2")
    page.keyboard.press("Enter")
    label.fill("Sin entrada")
    with page.expect_response("**/save/") as response:
        label.press("Enter")
    assert response.value.status == 404
    playwright.expect(label).to_have_text("Show preview")
    playwright.expect(button).to_be_focused()
    playwright.expect(page.get_by_role("status")).to_contain_text("Not saved")


def test_form_label_can_be_edited_or_focus_its_input(page):
    label = page.locator("label[for=name] .cartouche")
    label.click()
    page.get_by_role("button", name="Edit text").click()
    playwright.expect(label).to_be_focused()
    label.fill("Cancel this")
    label.press("Escape")
    playwright.expect(label).to_have_text("Name")
    label.click()
    page.get_by_role("button", name="Focus field").click()
    playwright.expect(page.get_by_role("textbox")).to_be_focused()

    checkbox = page.get_by_role("checkbox")
    for action in ("Check", "Uncheck"):
        page.locator("label[for=opt] .cartouche").click()
        page.get_by_role("button", name=action, exact=True).click()
        assert checkbox.is_checked() == (action == "Check")
