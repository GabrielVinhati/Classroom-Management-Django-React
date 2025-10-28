from datetime import date, timedelta

import pytest
from django.contrib.auth import get_user_model

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.enums import TipoRecurso
from core.selectors import aluno_has_access_to_recurso

User = get_user_model()


@pytest.fixture
def treinamento():
    return Treinamento.objects.create(nome='Test', descricao='')


@pytest.fixture
def turma_futura(treinamento):
    return Turma.objects.create(
        treinamento=treinamento,
        nome='Turma Futura',
        data_inicio=date.today() + timedelta(days=7),
        data_conclusao=date.today() + timedelta(days=30)
    )


@pytest.fixture
def turma_iniciada(treinamento):
    return Turma.objects.create(
        treinamento=treinamento,
        nome='Turma Iniciada',
        data_inicio=date.today() - timedelta(days=10),
        data_conclusao=date.today() + timedelta(days=20)
    )


@pytest.fixture
def aluno():
    user = User.objects.create_user(username='aluno', email='aluno@test.com', password='test')
    return Aluno.objects.create(user=user, nome='Aluno Test', email='aluno@test.com')


@pytest.fixture
def matricula_futura(turma_futura, aluno):
    return Matricula.objects.create(turma=turma_futura, aluno=aluno)


@pytest.fixture
def matricula_iniciada(turma_iniciada, aluno):
    return Matricula.objects.create(turma=turma_iniciada, aluno=aluno)


@pytest.mark.django_db
class TestRegrasAcesso:
    def test_recurso_previo_acessivel_antes_inicio(self, turma_futura, aluno, matricula_futura):
        recurso = Recurso.objects.create(
            turma=turma_futura,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Previo',
            acesso_previo=True,
            draft=False,
            video_url='https://example.com/video.mp4'
        )
        assert aluno_has_access_to_recurso(recurso, aluno.user) is True

    def test_recurso_normal_bloqueado_antes_inicio(self, turma_futura, aluno, matricula_futura):
        recurso = Recurso.objects.create(
            turma=turma_futura,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Normal',
            acesso_previo=False,
            draft=False,
            video_url='https://example.com/video.mp4'
        )
        assert aluno_has_access_to_recurso(recurso, aluno.user) is False

    def test_recurso_draft_bloqueado_apos_inicio(self, turma_iniciada, aluno, matricula_iniciada):
        recurso = Recurso.objects.create(
            turma=turma_iniciada,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Draft',
            acesso_previo=False,
            draft=True,
            video_url='https://example.com/video.mp4'
        )
        assert aluno_has_access_to_recurso(recurso, aluno.user) is False

    def test_recurso_publico_acessivel_apos_inicio(self, turma_iniciada, aluno, matricula_iniciada):
        recurso = Recurso.objects.create(
            turma=turma_iniciada,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Publico',
            acesso_previo=False,
            draft=False,
            video_url='https://example.com/video.mp4'
        )
        assert aluno_has_access_to_recurso(recurso, aluno.user) is True

