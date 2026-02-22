from django.db import models
from apps.core.models import TimeStampedModel

class Post(TimeStampedModel):
    """
    Modelo de Post para que el cliente pueda subir actualizaciones/noticias.
    """
    title = models.CharField(max_length=200, verbose_name="Título")
    content = models.TextField(verbose_name="Contenido")
    image = models.ImageField(upload_to="posts/%Y/%m/%d/", blank=True, null=True, verbose_name="Imagen")
    is_published = models.BooleanField(default=True, verbose_name="Publicado")

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
