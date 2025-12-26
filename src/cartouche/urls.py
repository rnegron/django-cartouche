"""URL routing for cartouche."""

from __future__ import annotations

from django.urls import path

from . import views

app_name = "cartouche"

urlpatterns = [
    path("save/", views.save, name="save"),
]
