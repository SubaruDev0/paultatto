"""Modelos de Core — modelo base abstracto usado por todas las apps."""
from django.db import models


class TimeStampedModel(models.Model):
    """Modelo base abstracto que añade campos created_at y updated_at."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SingletonModel(models.Model):
    """
    Modelo abstracto que fuerza solo una fila en la base de datos.
    Usado para SiteConfiguration y ThemeConfiguration.
    """

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        self._clear_cache()

    def delete(self, *args, **kwargs):
        pass  # Prevenir borrado

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def _clear_cache(self):
        from django.core.cache import cache
        cache.delete('site_config')
        cache.delete('theme_config')
        cache.delete('dynamic_css')
