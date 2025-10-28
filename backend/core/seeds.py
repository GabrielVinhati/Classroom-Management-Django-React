from datetime import date, timedelta

from django.contrib.auth import get_user_model

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.services import criar_aluno_com_usuario

User = get_user_model()


def seed_data():
    Matricula.objects.all().delete()
    Recurso.objects.all().delete()
    Treinamento.objects.all().delete()
    Turma.objects.all().delete()
    Aluno.objects.all().delete()

    treinamento1 = Treinamento.objects.create(
        nome='Django Profissional',
        descricao='Curso avançado de Django e REST APIs'
    )

    treinamento2 = Treinamento.objects.create(
        nome='React Avançado',
        descricao='React, TypeScript e boas práticas'
    )

    hoje = date.today()
    turma1 = Turma.objects.create(
        treinamento=treinamento1,
        nome='Turma 2024.1',
        data_inicio=hoje + timedelta(days=7),
        data_conclusao=hoje + timedelta(days=60)
    )

    turma2 = Turma.objects.create(
        treinamento=treinamento2,
        nome='Turma 2024.1',
        data_inicio=hoje - timedelta(days=10),
        data_conclusao=hoje + timedelta(days=50)
    )

    if not User.objects.filter(username='admin@teste.com').exists():
        admin = User.objects.create_superuser(
            username='admin@teste.com',
            email='admin@teste.com',
            password='Admin123!'
        )
    else:
        admin = User.objects.get(username='admin@teste.com')
        if not admin.is_superuser:
            admin.is_superuser = True
            admin.is_staff = True
            admin.save()

    aluno = criar_aluno_com_usuario(
        email='aluno@teste.com',
        password='Aluno123!',
        nome='João Silva',
        telefone='11999999999'
    )

    Matricula.objects.create(turma=turma1, aluno=aluno)
    Matricula.objects.create(turma=turma2, aluno=aluno)

    recurso1 = Recurso.objects.create(
        turma=turma1,
        tipo='VIDEO',
        acesso_previo=True,
        draft=False,
        nome='Introdução ao Django',
        descricao='Video introdutório',
        video_url='https://www.example.com/video1.mp4'
    )

    recurso2 = Recurso.objects.create(
        turma=turma1,
        tipo='PDF',
        acesso_previo=False,
        draft=False,
        nome='Documentação Oficial',
        descricao='Guia de referência'
    )

    recurso3 = Recurso.objects.create(
        turma=turma1,
        tipo='ZIP',
        acesso_previo=True,
        draft=False,
        nome='Material Complementar',
        descricao='Arquivos extras'
    )

    recurso4 = Recurso.objects.create(
        turma=turma2,
        tipo='VIDEO',
        acesso_previo=False,
        draft=True,
        nome='Video Rascunho',
        descricao='Em produção'
    )

    recurso5 = Recurso.objects.create(
        turma=turma2,
        tipo='VIDEO',
        acesso_previo=False,
        draft=False,
        nome='Hooks em React',
        descricao='Video sobre hooks',
        video_url='https://www.example.com/react-hooks.mp4'
    )

