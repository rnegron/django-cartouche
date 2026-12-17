# Installation

Cartouche requires Python 3.11 or later, Django 5.2 or later and GNU gettext.

## Check GNU gettext

```bash
msgfmt --version
xgettext --version
```

Cartouche uses `msgfmt` to validate and compile edits. Django uses `xgettext` to extract messages.

| Platform | Install |
| --- | --- |
| macOS with Homebrew | `brew install gettext` |
| Debian or Ubuntu | `sudo apt install gettext` |
| Fedora | `sudo dnf install gettext` |

## Install the development dependency

| Tool | Command |
| --- | --- |
| uv | `uv add --dev django-cartouche` |
| pip | `python -m pip install django-cartouche` |
| Poetry | `poetry add --group dev django-cartouche` |

Use `cartouche` in Django settings and Python imports.

[Configure Django and save your first translation](configuration.md)
