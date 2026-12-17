import json
from gettext import GNUTranslations

import polib
import pytest
from django.apps import apps
from django.test import Client

SAVE = "/editor/save/"
EDIT = {"locale": "pt-br", "msgid": "Open", "ctx": "verb", "msgstr": "Abrir"}


@pytest.fixture
def catalog(tmp_path, settings):
    settings.DEBUG = True
    root = tmp_path / "app/locale"
    settings.LOCALE_PATHS = [root]
    path = root / "pt_BR/LC_MESSAGES/django.po"
    path.parent.mkdir(parents=True)
    po = polib.POFile()
    po.metadata = {"Content-Type": "text/plain; charset=UTF-8"}
    po.append(polib.POEntry(msgid="Open", msgstr="Aberto"))
    po.append(polib.POEntry(msgid="Open", msgctxt="verb", flags=["fuzzy"]))
    po.append(polib.POEntry(msgid="Hi %s", flags=["python-format"]))
    po.save(str(path))
    return path


def manifest(response):
    script = response.content.split(b'<script id="cartouche-data" type="application/json">')[1]
    return json.loads(script.split(b"</script>")[0])


def test_render_and_save_contextual_translation(catalog):
    client = Client(enforce_csrf_checks=True)
    data = manifest(client.get("/"))
    assert [(t["msgid"], t["ctx"]) for t in data["t"] if t["msgid"] == "Open"] == [
        ("Open", None),
        ("Open", "verb"),
    ]
    assert client.post(data["saveUrl"], EDIT, "application/json").status_code == 403
    response = client.post(data["saveUrl"], EDIT, "application/json", HTTP_X_CSRFTOKEN=data["csrf"])
    assert response.json()["ok"]
    with catalog.with_suffix(".mo").open("rb") as binary:
        translations = GNUTranslations(binary)
    assert translations.gettext("Open") == "Aberto"
    assert translations.pgettext("verb", "Open") == "Abrir"
    assert not polib.pofile(str(catalog)).find("Open", msgctxt="verb").flags


def test_only_project_app_catalogs_are_discovered(client, catalog, tmp_path, settings, monkeypatch):
    settings.LOCALE_PATHS = []
    app = tmp_path / "app"
    monkeypatch.setattr(apps.get_app_config("cartouche"), "path", str(app))
    settings.BASE_DIR = tmp_path / "project"
    assert client.post(SAVE, EDIT, "application/json").status_code == 404
    settings.BASE_DIR = tmp_path
    assert client.post(SAVE, EDIT, "application/json").status_code == 200


def test_compile_failures_preserve_both_catalogs(client, catalog, monkeypatch):
    assert client.post(SAVE, EDIT, "application/json").status_code == 200
    binary = catalog.with_suffix(".mo")
    before = catalog.read_bytes(), binary.read_bytes()
    invalid = dict(EDIT, msgid="Hi %s", ctx=None, msgstr="Olá %d")
    assert client.post(SAVE, invalid, "application/json").status_code == 400
    monkeypatch.setenv("PATH", "")
    assert client.post(SAVE, EDIT, "application/json").status_code == 500
    assert (catalog.read_bytes(), binary.read_bytes()) == before


def test_invalid_edits_never_write(client, catalog):
    before = catalog.read_bytes()
    for invalid in [
        [],
        {},
        dict(EDIT, locale="../pt_BR"),
        dict(EDIT, msgstr=1),
        dict(EDIT, ctx=[]),
    ]:
        assert client.post(SAVE, invalid, "application/json").status_code == 400
    for missing in [dict(EDIT, ctx="noun"), dict(EDIT, locale="pt-pt")]:
        assert client.post(SAVE, missing, "application/json").status_code == 404
    assert catalog.read_bytes() == before


def test_manifest_is_escaped_and_request_scoped(client, settings):
    settings.DEBUG = True
    label = "</script><script>alert(1)</script>"
    assert label in [t["msgid"] for t in manifest(client.get("/", {"label": label}))["t"]]
    assert label not in [t["msgid"] for t in manifest(client.get("/"))["t"]]
    assert b"".join(client.get("/stream/").streaming_content) == b"<body></body>"


def test_editor_disabled_outside_debug(client, settings):
    settings.DEBUG = False
    assert b"cartouche" not in client.get("/").content
    assert client.post(SAVE, EDIT, "application/json").status_code == 403
