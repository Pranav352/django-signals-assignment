from django.apps import AppConfig


class Q1Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Q1'

    def ready(self):
        import Q1.signals  # IMPORTANT
