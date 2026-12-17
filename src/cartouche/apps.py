from django.apps import AppConfig


class CartoucheConfig(AppConfig):
    name = "cartouche"

    def ready(self) -> None:
        from django.conf import settings

        if settings.DEBUG:
            from cartouche import tracking

            tracking.install_tracker()
