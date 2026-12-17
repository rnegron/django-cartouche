# django-cartouche

[![PyPI](https://img.shields.io/pypi/v/django-cartouche)](https://pypi.org/project/django-cartouche/)
[![Published on Django Packages](https://img.shields.io/badge/Published%20on-Django%20Packages-0c3c26)](https://djangopackages.org/packages/p/django-cartouche/)
[![CI](https://github.com/rnegron/django-cartouche/actions/workflows/ci.yml/badge.svg)](https://github.com/rnegron/django-cartouche/actions/workflows/ci.yml)
[![docs](https://app.readthedocs.org/projects/django-cartouche/badge)](https://django-cartouche.readthedocs.io/en/latest/)
[![codecov](https://codecov.io/github/rnegron/django-cartouche/graph/badge.svg?token=EMRGIAU3UZ)](https://codecov.io/github/rnegron/django-cartouche)

Edit Django translations in your browser. Click an underlined label, change the text and press **Enter**. Cartouche saves the change in your local `.po` file and compiles the catalog.

[Documentation](https://django-cartouche.readthedocs.io/en/latest/) · [Report an issue](https://github.com/rnegron/django-cartouche/issues)

## Try the demo

The demo requires [uv](https://docs.astral.sh/uv/) and GNU gettext.

```bash
cd demo
uv run python manage.py compilemessages
uv run python manage.py runserver
```

Open [the demo](http://127.0.0.1:8000/). Replace **¡Hola, mundo!** with **¡Buenos días!** and press **Enter**. Check the saved translation in `demo/locale/es/LC_MESSAGES/django.po`.

![Cartouche showing Edit text and Show greeting beneath the Spanish button Mostrar saludo](https://raw.githubusercontent.com/rnegron/django-cartouche/main/docs/demo.png)

## Add Cartouche to your project

Cartouche requires Python 3.11 or later, Django 5.2 or later and GNU gettext.

Install Cartouche in your development environment with `uv add --dev django-cartouche` or `python -m pip install django-cartouche`.

**Keep the editor on localhost.** Anyone who can access it can change your translation files.

Set `DEBUG=True` in your development settings. Add Cartouche to the end of the middleware list, after `LocaleMiddleware` if present.

```python
INSTALLED_APPS += ["cartouche"]
MIDDLEWARE += ["cartouche.middleware.CartoucheMiddleware"]
```

In your root `urls.py`, add the editor routes after defining `urlpatterns`.

```python
from django.conf import settings
from django.urls import include, path

if settings.DEBUG and "cartouche" in settings.INSTALLED_APPS:
    urlpatterns += [path("cartouche/", include("cartouche.urls"))]
```

Set the page language in your base template. Cartouche uses it to select the catalog.

```html
{% load i18n %}
{% get_current_language as language %}
<!doctype html>
<html lang="{{ language }}">
```

[Prepare a catalog and save your first translation](https://django-cartouche.readthedocs.io/en/latest/configuration/). Cartouche edits existing singular entries in `LOCALE_PATHS` and project apps under `BASE_DIR`.

## Using the editor

- Click an underlined phrase. Press **Enter** or click away to save. Press **Escape** to cancel.
- Click a link or button label, or focus the control and press **F2**. Choose **Edit text** to translate it.
- Cartouche updates repeated labels together. Use `translate="no"` to protect unrelated text that matches a translation.

See [the editor guide](https://django-cartouche.readthedocs.io/en/latest/editing/) for form controls, matching rules and troubleshooting.

## Development

```bash
uv sync --locked
uv run pre-commit install
uv run ruff check src tests demo
uv run ruff format --check src tests demo
uv run pytest --cov
uv run mkdocs serve
```

### Browser tests

```bash
uv run --group browser playwright install --only-shell chromium
uv run --group browser pytest tests/test_browser.py
```

Use [Conventional Commits](https://www.conventionalcommits.org/). Run `uv run cz commit` for help writing the message.

[Share feedback](https://github.com/rnegron/django-cartouche/issues/new?template=feedback.md) · [Changelog](https://github.com/rnegron/django-cartouche/blob/main/CHANGELOG.md)
