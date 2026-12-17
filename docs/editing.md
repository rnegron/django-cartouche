# Using the editor

Cartouche marks text that differs from the source with a blue dotted underline. An amber dashed underline means the text matches the source.

## Edit and save

Click an underlined phrase to edit it. Saving updates all occurrences with the same message and context.

| Action | Result |
| --- | --- |
| Press **Enter** or move focus away | Save the edit |
| Press **Escape** while editing | Discard the unsaved change |
| Clear the text and save | Remove the translation and show the source text |

Cartouche uses the `lang` attribute on `<html>` to select the catalog. For example, `pt-br` maps to `pt_BR/LC_MESSAGES/django.po`. Cartouche validates a temporary copy with `msgfmt` before replacing the source and compiled files. If compilation fails, Cartouche leaves both files unchanged.

## Links, buttons and form labels

Click the underlined label and choose **Edit text** to change its translation.

| Control | Second choice |
| --- | --- |
| Link | **Open link** |
| Button | The source message, such as **Show greeting** |
| Text field or dropdown label | **Focus field** |
| Checkbox label | **Check** or **Uncheck** |
| Radio button label | **Select** |
| Disclosure summary | **Show details** or **Hide details** |

Press **F2** on a focused link or button. Move between choices with **Tab** or **Shift+Tab**. Press **Enter** to choose an action or **Escape** to close the menu.

## Which text is editable?

Cartouche matches whole text nodes against singular `gettext` and `pgettext` results for the current request.

Keep punctuation inside the translated message. If a value follows a label, wrap the label in its own element.

```html
{% load i18n %}
<p><span>{% translate "Total" %}</span>: {{ amount }}</p>
```

- If two different messages or contexts render identically, Cartouche skips the ambiguous text.
- Use `translate="no"` to exclude unrelated text that matches a translation.
- Cartouche skips plurals, messages split across elements, HTML attributes and content added after page load.

## Troubleshooting

**No underlines appear.** Check `DEBUG`, the middleware order and the closing `</body>` tag. Run `python manage.py findstatic cartouche/editor.js cartouche/editor.css` to verify that Django finds both assets.

**One message is missing.** Check whether the label shares a text node with a value or punctuation. If you use `pgettext`, check that the context matches the catalog entry.

**The editor says "Not saved."** Cartouche restores the previous text. Verify the page language and catalog entry, including the context. Run `makemessages` for new strings. Check directory permissions and the server log for gettext errors, such as missing format placeholders.

**Reloading shows the old text.** Use Django's development server with autoreload enabled. Wait for Django to detect the updated `.mo` file before reloading.
