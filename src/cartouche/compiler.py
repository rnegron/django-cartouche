import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock

import polib
from django.apps import apps
from django.conf import settings
from django.utils.translation import to_locale

_catalog_lock = Lock()


def _locale_dirs():
    yield from map(Path, settings.LOCALE_PATHS)
    project = Path(getattr(settings, "BASE_DIR", ".")).resolve()
    environment = Path(sys.prefix).resolve()
    for app in apps.get_app_configs():
        root = (Path(app.path) / "locale").resolve()
        if root.is_relative_to(project) and not root.is_relative_to(environment):
            yield root


def update_translation(
    msgid: str, new_msgstr: str, locale: str, context: str | None = None
) -> Path | None:
    if not re.fullmatch(r"[a-zA-Z]{2,3}(?:[-_][a-zA-Z0-9]{2,8})*", locale):
        raise ValueError("Invalid locale")

    locale = to_locale(locale.replace("_", "-"))
    with _catalog_lock:
        for root in _locale_dirs():
            path = root / locale / "LC_MESSAGES" / "django.po"
            if not path.is_file():
                continue
            po = polib.pofile(str(path))
            entry = po.find(msgid, msgctxt=context)
            if not entry or entry.msgid_plural:
                continue

            entry.msgstr = new_msgstr
            entry.flags = [flag for flag in entry.flags if flag != "fuzzy"]
            _save(po, path)
            return path
    return None


def _save(po: polib.POFile, path: Path) -> None:
    with TemporaryDirectory(dir=path.parent) as directory:
        source = Path(directory) / path.name
        binary = source.with_suffix(".mo")
        po.save(str(source))
        if subprocess.run(["msgfmt", "--check-format", "-o", binary, source]).returncode:
            raise ValueError("Invalid translation")
        source.replace(path)
        binary.replace(path.with_suffix(".mo"))
