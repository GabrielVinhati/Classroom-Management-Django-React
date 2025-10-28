from datetime import date, timedelta

import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.enums import TipoRecurso

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user_admin():
    return User.objects.create_superuser(username='admin', email='admin@test.com', password='admin123')


@pytest.fixture
def treinamento():
    return Treinamento.objects.create(nome='Test', descricao='')


@pytest.mark.django_db
class TestAdminAPI:
    def test_admin_can_create_treinamento(self, api_client, user_admin):
        api_client.force_authenticate(user=user_admin)
        data = {'nome': 'Novo Treinamento', 'descricao': 'Descrição'}
        response = api_client.post('/api/treinamentos/', data)
        assert response.status_code == 201
        assert response.data['nome'] == 'Novo Treinamento'

    def test_admin_can_create_turma(self, api_client, user_admin, treinamento):
        api_client.force_authenticate(user=user_admin)
        data = {
            'treinamento': treinamento.id,
            'nome': 'Nova Turma',
            'data_inicio': str(date.today()),
            'data_conclusao': str(date.today() + timedelta(days=30))
        }
        response = api_client.post('/api/turmas/', data)
        assert response.status_code == 201

    def test_admin_can_access_all_recursos(self, api_client, user_admin, treinamento):
        turma = Turma.objects.create(
            treinamento=treinamento,
            nome='Turma',
            data_inicio=date.today(),
            data_conclusao=date.today() + timedelta(days=30)
        )
        Recurso.objects.create(
            turma=turma,
            tipo=TipoRecurso.VIDEO,
            nome='Recurso',
            video_url='https://example.com/video.mp4'
        )

        api_client.force_authenticate(user=user_admin)
        response = api_client.get('/api/recursos/')
        assert response.status_code == 200

