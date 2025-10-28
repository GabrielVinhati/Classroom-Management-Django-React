from datetime import date, timedelta

import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.validators import URLValidator

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.enums import TipoRecurso

User = get_user_model()


@pytest.fixture
def treinamento():
    return Treinamento.objects.create(
        nome='Teste Treinamento',
        descricao='Descrição teste'
    )


@pytest.fixture
def turma(treinamento):
    return Turma.objects.create(
        treinamento=treinamento,
        nome='Turma Teste',
        data_inicio=date.today(),
        data_conclusao=date.today() + timedelta(days=30)
    )


@pytest.fixture
def user():
    return User.objects.create_user(username='testuser', email='test@test.com', password='test123')


@pytest.fixture
def aluno(user):
    return Aluno.objects.create(user=user, nome='Teste Aluno', email='test@test.com')


@pytest.mark.django_db
class TestTreinamento:
    def test_create_treinamento(self):
        treinamento = Treinamento.objects.create(nome='Test', descricao='Desc')
        assert treinamento.nome == 'Test'
        assert str(treinamento) == 'Test'

    def test_treinamento_ordering(self, treinamento):
        Treinamento.objects.create(nome='A', descricao='')
        treinamentos = list(Treinamento.objects.all())
        assert treinamentos[0].nome == 'A'


@pytest.mark.django_db
class TestTurma:
    def test_create_turma(self, treinamento):
        turma = Turma.objects.create(
            treinamento=treinamento,
            nome='Turma Test',
            data_inicio=date.today(),
            data_conclusao=date.today() + timedelta(days=30)
        )
        assert turma.treinamento == treinamento

    def test_turma_str(self, turma):
        assert 'Teste Treinamento' in str(turma)


@pytest.mark.django_db
class TestRecurso:
    def test_create_recurso_video_com_url(self, turma):
        recurso = Recurso.objects.create(
            turma=turma,
            tipo=TipoRecurso.VIDEO,
            nome='Video Test',
            video_url='https://example.com/video.mp4'
        )
        assert recurso.tipo == TipoRecurso.VIDEO

    def test_recurso_clean_validation_error(self, turma):
        with pytest.raises(ValidationError):
            recurso = Recurso(
                turma=turma,
                tipo=TipoRecurso.VIDEO,
                nome='Video Invalido'
            )
            recurso.full_clean()


@pytest.mark.django_db
class TestMatricula:
    def test_matricula_unique_together(self, turma, aluno):
        Matricula.objects.create(turma=turma, aluno=aluno)
        with pytest.raises(Exception):
            Matricula.objects.create(turma=turma, aluno=aluno)

