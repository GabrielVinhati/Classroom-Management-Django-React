from django.contrib import admin

from .models import Aluno, Matricula, Recurso, Treinamento, Turma


@admin.register(Treinamento)
class TreinamentoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao']
    search_fields = ['nome']


@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'treinamento', 'data_inicio', 'data_conclusao']
    search_fields = ['nome', 'treinamento__nome']
    list_filter = ['data_inicio', 'data_conclusao']


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'telefone']
    search_fields = ['nome', 'email']


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ['aluno', 'turma']
    search_fields = ['aluno__nome', 'turma__nome']


@admin.register(Recurso)
class RecursoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'turma', 'tipo', 'acesso_previo', 'draft']
    search_fields = ['nome', 'turma__nome']
    list_filter = ['tipo', 'acesso_previo', 'draft']

