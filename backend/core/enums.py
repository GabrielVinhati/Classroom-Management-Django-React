from django.db import models


class TipoRecurso(models.TextChoices):
    VIDEO = 'VIDEO', 'Vídeo'
    PDF = 'PDF', 'PDF'
    ZIP = 'ZIP', 'ZIP'

