
from django.apps import AppConfig
class ArticlesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'articles'
    def ready(self):
        try:
            import articles.signals  # noqa
        except Exception:
            pass
