# Configure Django

!!! warning "Local development only"
    Anyone who can access the editor can change your translation files. Keep the server on localhost.

## Enable the editor

Set `DEBUG=True` and `USE_I18N=True` in your development settings. Keep `django.contrib.staticfiles` and `CsrfViewMiddleware` enabled. Add Cartouche after `LocaleMiddleware` if your project uses it.

```python
INSTALLED_APPS += ["cartouche"]
MIDDLEWARE += ["cartouche.middleware.CartoucheMiddleware"]
```

In the root `urls.py`, append the editor routes to `urlpatterns`.

```python
from django.conf import settings
from django.urls import include, path

if settings.DEBUG and "cartouche" in settings.INSTALLED_APPS:
    urlpatterns += [path("cartouche/", include("cartouche.urls"))]
```

The `cartouche/` prefix is configurable.

## Choose a catalog

Cartouche searches the directories in `LOCALE_PATHS` in order. It then checks installed apps under `BASE_DIR`, skipping apps in the Python environment. It updates the first singular entry that matches both the source message and its context.

Add any external catalog directories to `LOCALE_PATHS`.

For a new Spanish catalog, create a `locale` directory beside `manage.py` and add these development settings.

```python
LANGUAGE_CODE = "es"
LOCALE_PATHS = [BASE_DIR / "locale"]
```

If you use `LocaleMiddleware`, select Spanish in your application. The request's active language can override `LANGUAGE_CODE`.

## Mark a message

Cartouche uses `<html lang>` to select the catalog.

```html
{% load i18n %}
{% get_current_language as language %}
<!doctype html>
<html lang="{{ language }}">
<head><title>Cartouche</title></head>
<body>
  <h1>{% translate "Hello, world!" %}</h1>
</body>
</html>
```

For an existing site, set `lang` in the base template and load `i18n` in each template that uses `translate`.

## Save your first translation

```bash
python manage.py makemessages -l es
python manage.py compilemessages -l es
python manage.py runserver
```

Replace **Hello, world!** with **¡Hola, mundo!** and press **Enter**. Check `locale/es/LC_MESSAGES/django.po` for the updated entry.

```po
msgid "Hello, world!"
msgstr "¡Hola, mundo!"
```

Cartouche edits existing entries and compiles the catalog when you save. Run `makemessages` again when you add or change source messages.

[Editor controls and troubleshooting](editing.md)
