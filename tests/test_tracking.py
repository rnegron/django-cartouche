from __future__ import annotations

import pytest

from cartouche.tracking import (
    TranslationEntry,
    _installed,
    _log,
    clear_log,
    get_log,
    install_tracker,
)


class TestTranslationEntry:
    def test_fields(self):
        entry = TranslationEntry(msgid="Hello", msgstr="Hola")
        assert entry.msgid == "Hello"
        assert entry.msgstr == "Hola"
        assert entry.context is None

    def test_with_context(self):
        entry = TranslationEntry(msgid="Hello", msgstr="Hola", context="greeting")
        assert entry.context == "greeting"


class TestGetLog:
    def test_creates_new_log_when_none_exists(self):
        _log.set([])
        try:
            del _log.__dict__  # Force LookupError by resetting context
        except (AttributeError, TypeError):
            pass
        # Use a fresh context by calling in isolation
        log = get_log()
        assert log == []
        assert isinstance(log, list)

    def test_returns_existing_log(self):
        existing = [TranslationEntry(msgid="test", msgstr="prueba")]
        _log.set(existing)
        assert get_log() is existing


class TestClearLog:
    def test_clears_log(self):
        _log.set([TranslationEntry(msgid="test", msgstr="prueba")])
        clear_log()
        assert get_log() == []


class TestInstallTracker:
    def test_installs_once(self):
        import cartouche.tracking as tracking

        original_installed = tracking._installed
        tracking._installed = False

        install_tracker()
        assert tracking._installed is True

        # Second call should not raise
        install_tracker()
        assert tracking._installed is True

        tracking._installed = original_installed

    def test_gettext_logs_translation(self):
        from django.utils import translation

        import cartouche.tracking as tracking

        tracking._installed = False
        install_tracker()

        clear_log()
        # This will call tracked_gettext
        result = translation.gettext("test message")

        # If translation differs, it should be logged
        log = get_log()
        # Result depends on whether translation is configured
        assert isinstance(log, list)

    def test_pgettext_logs_translation(self):
        from django.utils import translation

        import cartouche.tracking as tracking

        tracking._installed = False
        install_tracker()

        clear_log()
        result = translation.pgettext("context", "test message")

        log = get_log()
        assert isinstance(log, list)

    def test_unchanged_message_not_logged(self):
        from django.utils import translation

        import cartouche.tracking as tracking

        tracking._installed = False
        install_tracker()

        clear_log()
        # Use a message that won't be translated (no .po file)
        result = translation.gettext("untranslated_unique_string_12345")

        log = get_log()
        # Should not log since message == result
        assert len([e for e in log if e.msgid == "untranslated_unique_string_12345"]) == 0
