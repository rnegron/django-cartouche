from django.http import HttpResponse, StreamingHttpResponse
from django.urls import include, path
from django.utils.translation import gettext, pgettext


def page(request):
    label = request.GET.get("label", "Open")
    return HttpResponse(f"<body>{gettext(label)} {gettext(label)} {pgettext('verb', label)}</body>")


urlpatterns = [
    path("", page),
    path("stream/", lambda request: StreamingHttpResponse([b"<body></body>"])),
    path("editor/", include("cartouche.urls")),
]
