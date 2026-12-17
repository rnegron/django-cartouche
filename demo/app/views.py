from django.shortcuts import render
from django.utils.translation import gettext as _


def index(request):
    context = {
        "greeting": _("Hello, world!"),
        "description": _("Click the greeting above to edit it."),
        "instructions": _("Press Enter to save or Escape to cancel."),
        "untranslated_note": _("This string has no translation yet."),
        "untranslated_action": _("Add a translation by clicking here."),
    }
    return render(request, "app/index.html", context)
