# django-cartouche

Click an underlined phrase on your Django site to edit its translation. When you save, Cartouche updates the local `.po` file and compiles it for Django.

[Install Cartouche](installation.md) · [Configure Django](configuration.md) · [Use the editor](editing.md)

## Try the Spanish demo

The demo requires Python 3.11 or later, [uv](https://docs.astral.sh/uv/) and [GNU gettext](installation.md#check-gnu-gettext).

```bash
git clone https://github.com/rnegron/django-cartouche.git
cd django-cartouche/demo
uv run python manage.py compilemessages
uv run python manage.py runserver
```

1. In [the demo](http://127.0.0.1:8000/), replace **¡Hola, mundo!** with **¡Buenos días!** and press **Enter**. Reload the page. Check the entry in `demo/locale/es/LC_MESSAGES/django.po`.
2. Replace **Untranslated Strings** with **Textos sin traducir**. Press **Escape** to discard the edit.
3. Click **Mostrar saludo**. Choose **Edit text** to translate the label or **Show greeting** to run the button's action.

![Spanish demo with the Edit text and Show greeting actions beneath Mostrar saludo](demo.png)

Clear a translation and save to restore the source text.
