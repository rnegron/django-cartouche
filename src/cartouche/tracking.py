from contextlib import contextmanager
from contextvars import ContextVar
from functools import cache

from django.utils import translation

_entries: ContextVar[dict | None] = ContextVar("cartouche_entries", default=None)


@contextmanager
def capture_translations():
    entries = {}
    token = _entries.set(entries)
    try:
        yield entries.values()
    finally:
        _entries.reset(token)


def _record(message: str, result: str, context: str | None = None) -> str:
    entries = _entries.get()
    if entries is not None and message:
        entries[message, context] = {"msgid": message, "msgstr": result, "ctx": context}
    return result


@cache
def install_tracker() -> None:
    backend = translation._trans
    gettext, pgettext = backend.gettext, backend.pgettext

    def tracked_gettext(message):
        return _record(message, gettext(message))

    def tracked_pgettext(context, message):
        return _record(message, pgettext(context, message), context)

    backend.gettext = tracked_gettext
    backend.pgettext = tracked_pgettext
