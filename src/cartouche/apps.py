"""Django app configuration for cartouche."""

from __future__ import annotations

from django.apps import AppConfig


class CartoucheConfig(AppConfig):
    """Configuration for the cartouche translation editor."""

    name = "cartouche"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self) -> None:
        """Install the translation tracker when DEBUG is enabled."""
        from django.conf import settings

        if settings.DEBUG:
            from . import tracking

            tracking.install_tracker()
