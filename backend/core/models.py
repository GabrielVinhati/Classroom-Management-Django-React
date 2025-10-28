from django.core.validators import URLValidator
from django.db import models

from .enums import TipoRecurso
from .validators import validate_file_extension, validate_file_size


class Treinamento(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Turma(models.Model):
    treinamento = models.ForeignKey(Treinamento, on_delete=models.CASCADE, related_name='turmas')
    nome = models.CharField(max_length=200)
    data_inicio = models.DateField()
    data_conclusao = models.DateField()
    link_acesso = models.URLField(validators=[URLValidator()], blank=True)

    class Meta:
        ordering = ['-data_inicio']

    def __str__(self):
        return f'{self.treinamento.nome} - {self.nome}'

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.data_conclusao < self.data_inicio:
            raise ValidationError('Data de conclusão deve ser posterior à data de início')


class Aluno(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE, related_name='aluno')
    nome = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Matricula(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, related_name='matriculas')
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='matriculas')

    class Meta:
        unique_together = [['turma', 'aluno']]
        ordering = ['-turma__data_inicio']

    def __str__(self):
        return f'{self.aluno.nome} em {self.turma.nome}'


class Recurso(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, related_name='recursos')
    tipo = models.CharField(max_length=10, choices=TipoRecurso.choices)
    acesso_previo = models.BooleanField(default=False)
    draft = models.BooleanField(default=False)
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    arquivo = models.FileField(
        upload_to='recursos/',
        validators=[validate_file_extension, validate_file_size],
        blank=True,
        null=True
    )
    video_url = models.URLField(validators=[URLValidator()], blank=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.tipo == TipoRecurso.VIDEO:
            if not self.video_url and not self.arquivo:
                raise ValidationError('Recurso vídeo deve ter video_url ou arquivo')
        elif self.tipo in [TipoRecurso.PDF, TipoRecurso.ZIP]:
            if not self.arquivo:
                raise ValidationError(f'Recurso {self.tipo} deve ter arquivo')

