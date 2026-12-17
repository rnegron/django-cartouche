# Changelog

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## v0.4.0 (2026-12-17)

### Compatibility

- Cartouche now requires Python 3.11 or later and Django 5.2 or later.
- If you keep catalogs outside `BASE_DIR`, add their directories to `LOCALE_PATHS`.

### Editor

- Press **F2** on a link or button to edit its label or use the control. The menu names the action for each control.
- Dotted underlines mark translations that differ from the source. Dashed underlines mark text that matches it.
- Cartouche matches whole text nodes and skips ambiguous matches. Saving a label updates its other copies on the page.
- The editor confirms saves and restores the previous text if a save fails.

### Catalogs and tracking

- Cartouche tracks translations only during a request.
- Regional language codes such as `pt-br` now select the corresponding catalog directory, such as `pt_BR`.
- Cartouche validates edits with GNU gettext before replacing the catalog files.
- The Spanish demo includes translations for the link and button labels.

## v0.3.2 (2026-01-10)

### Fix

- sync untranslated class after save
- harden editor with dynamic URL and error handling
- clear fuzzy flag, validate input, escape JSON safely

## v0.3.1 (2026-01-10)

### Fix

- clear translation cache after save to persist edits

## v0.3.0 (2026-01-10)

### Feat

- add contextual menu for editing translations in links

## v0.2.1 (2025-12-26)

## v0.2.0 (2025-12-26)

### Feat

- show untranslated strings with visual distinction

### Fix

- **tracking**: patch _trans.gettext to track lazy translations

### Refactor

- use dynamic versioning via importlib.metadata

## v0.1.0 (2025-12-26)

### Added

- Initial release of django-cartouche
- Translation tracking via patched `gettext` and `pgettext` functions
- Middleware to inject translation manifest and editor assets into HTML responses
- Frontend editor with contentEditable spans for inline translation editing
- `.po` file compiler that updates msgstr and runs `compilemessages`
- Debug-only activation for development safety
- Support for Django 4.2+ and Python 3.10+
- Comprehensive test suite with pytest-django
- MkDocs documentation site
- GitHub Actions CI workflows
- Pre-commit hooks with commitizen for conventional commits
