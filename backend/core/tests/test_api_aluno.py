from datetime import date, timedelta

import pytest
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APIClient

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.enums import TipoRecurso

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user_aluno():
    return User.objects.create_user(username='aluno', email='aluno@test.com', password='test123')


@pytest.fixture
def aluno(user_aluno):
    return Aluno.objects.create(user=user_aluno, nome='Aluno Test', email='aluno@test.com')


@pytest.fixture
def treinamento():
    return Treinamento.objects.create(nome='Test', descricao='')


@pytest.fixture
def turma_iniciada(treinamento):
    return Turma.objects.create(
        treinamento=treinamento,
        nome='Turma Iniciada',
        data_inicio=date.today() - timedelta(days=10),
        data_conclusao=date.today() + timedelta(days=20)
    )


@pytest.fixture
def matricula(aluno, turma_iniciada):
    return Matricula.objects.create(turma=turma_iniciada, aluno=aluno)


@pytest.mark.django_db
class TestPainelAluno:
    def test_painel_requer_autenticacao(self, api_client):
        response = api_client.get('/api/painel/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_painel_retorna_turmas_aluno(self, api_client, user_aluno, aluno, matricula):
        api_client.force_authenticate(user=user_aluno)
        response = api_client.get('/api/painel/')
        assert response.status_code == status.HTTP_200_OK
        assert 'turmas' in response.data

    def test_painel_filtra_recursos_elegiveis(self, api_client, user_aluno, aluno, matricula, turma_iniciada):
        Recurso.objects.create(
            turma=turma_iniciada,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Publico',
            acesso_previo=False,
            draft=False,
            video_url='https://example.com/video.mp4'
        )

        Recurso.objects.create(
            turma=turma_iniciada,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Draft',
            acesso_previo=False,
            draft=True,
            video_url='https://example.com/video2.mp4'
        )

        api_client.force_authenticate(user=user_aluno)
        response = api_client.get('/api/painel/')
        assert response.status_code == status.HTTP_200_OK
        recursos = response.data['turmas'][0]['recursos']
        assert len(recursos) == 1
        assert recursos[0]['nome'] == 'Recurso Publico'


@pytest.mark.django_db
class TestAcessoAluno:
    def test_aluno_nao_ve_recursos_de_outros(self, api_client, user_aluno, aluno, matricula, turma_iniciada):
        Recurso.objects.create(
            turma=turma_iniciada,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso Exclusivo',
            acesso_previo=False,
            draft=False,
            video_url='https://example.com/video.mp4'
        )

        api_client.force_authenticate(user=user_aluno)
        response = api_client.get('/api/recursos/')
        assert response.status_code == status.HTTP_200_OK

