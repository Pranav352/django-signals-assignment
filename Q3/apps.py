from django.apps import AppConfig


class Q3Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Q3'

    def ready(self):
        import Q3.signals  # IMPORTANT
