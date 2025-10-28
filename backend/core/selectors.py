from datetime import date

from django.contrib.auth import get_user_model
from django.db.models import Q

from .models import Aluno, Matricula, Recurso, Turma

User = get_user_model()


def get_aluno_by_user(user):
    try:
        return Aluno.objects.get(user=user)
    except Aluno.DoesNotExist:
        return None


def get_aluno_matriculas(aluno):
    return Matricula.objects.filter(aluno=aluno).select_related('turma__treinamento')


def aluno_has_access_to_recurso(recurso, user):
    try:
        aluno = Aluno.objects.get(user=user)
    except Aluno.DoesNotExist:
        return False

    try:
        matricula = Matricula.objects.get(turma=recurso.turma, aluno=aluno)
    except Matricula.DoesNotExist:
        return False

    today = date.today()

    if today < recurso.turma.data_inicio:
        if not recurso.acesso_previo:
            return False

    if today >= recurso.turma.data_inicio:
        if recurso.draft:
            return False

    return True


def get_aluno_eligible_recursos(aluno, turma=None):
    today = date.today()
    matriculas = Matricula.objects.filter(aluno=aluno)

    if turma:
        matriculas = matriculas.filter(turma=turma)

    turmas = Turma.objects.filter(id__in=matriculas.values_list('turma', flat=True))

    recursos = Recurso.objects.filter(turma__in=turmas)

    if turma:
        if today < turma.data_inicio:
            recursos = recursos.filter(acesso_previo=True)
        else:
            recursos = recursos.filter(draft=False)
    else:
        acesso_previo_query = Q(
            turma__data_inicio__gt=today,
            acesso_previo=True
        )
        nao_draft_query = Q(
            turma__data_inicio__lte=today,
            draft=False
        )
        recursos = recursos.filter(acesso_previo_query | nao_draft_query)

    return recursos.select_related('turma__treinamento')


def get_painel_dados(aluno):
    matriculas = get_aluno_matriculas(aluno)
    turmas = []

    for matricula in matriculas:
        recursos = get_aluno_eligible_recursos(aluno, matricula.turma)
        turmas.append({
            'turma': matricula.turma,
            'recursos': recursos,
        })

    return turmas

