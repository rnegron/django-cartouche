from django.conf import settings
from django.middleware.csrf import get_token
from django.templatetags.static import static
from django.urls import reverse
from django.utils.html import json_script

from cartouche.tracking import capture_translations


class CartoucheMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not settings.DEBUG:
            return self.get_response(request)

        with capture_translations() as entries:
            response = self.get_response(request)

        if (
            response.status_code != 200
            or response.streaming
            or response.has_header("Content-Encoding")
            or not response.get("Content-Type", "").startswith("text/html")
        ):
            return response

        body, end, tail = response.content.rpartition(b"</body>")
        if end and entries:
            data = {
                "t": list(entries),
                "csrf": get_token(request),
                "saveUrl": reverse("cartouche:save"),
            }
            snippet = f"""
{json_script(data, "cartouche-data")}
<link rel="stylesheet" href="{static("cartouche/editor.css")}">
<script src="{static("cartouche/editor.js")}" defer></script>
"""
            response.content = body + snippet.encode(response.charset) + end + tail
            del response["Content-Length"]
        return response
