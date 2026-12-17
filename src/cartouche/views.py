import json

from django.conf import settings
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden, JsonResponse
from django.views.decorators.http import require_POST

from cartouche.compiler import update_translation


@require_POST
def save(request: HttpRequest) -> HttpResponse:
    if not settings.DEBUG:
        return HttpResponseForbidden()

    try:
        data = json.loads(request.body)
        msgid, msgstr, locale = data["msgid"], data["msgstr"], data["locale"]
        context = data.get("ctx")
        if not all(isinstance(s, str) for s in (msgid, msgstr, locale)) or not msgid:
            raise ValueError
        if context is not None and not isinstance(context, str):
            raise ValueError
        path = update_translation(msgid, msgstr, locale, context)
    except (KeyError, TypeError, ValueError):
        return JsonResponse({"ok": False, "error": "Invalid translation"}, status=400)
    except OSError:
        return JsonResponse({"ok": False, "error": "Could not save translation"}, status=500)

    if not path:
        return JsonResponse({"ok": False, "error": "msgid not found"}, status=404)
    return JsonResponse({"ok": True, "file": str(path)})
