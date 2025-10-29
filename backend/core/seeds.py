from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile # Import para criar arquivos dummy

from core.models import Aluno, Matricula, Recurso, Treinamento, Turma
from core.services import criar_aluno_com_usuario

User = get_user_model()


def seed_data():
    # Ordem de deleção correta para evitar FK constraints
    Matricula.objects.all().delete()
    Recurso.objects.all().delete()
    Turma.objects.all().delete()
    Treinamento.objects.all().delete()
    # Mantemos Aluno e User para não perder o aluno@teste.com, se ele já existir
    # Aluno.objects.exclude(email='aluno@teste.com').delete() # Opcional: deletar outros alunos

    treinamento1 = Treinamento.objects.create(
        nome='Django Profissional',
        descricao='Curso avançado de Django e REST APIs'
    )

    treinamento2 = Treinamento.objects.create(
        nome='React Avançado',
        descricao='React, TypeScript e boas práticas'
    )

    hoje = date.today()

    # Turma que ainda vai começar (para testar acesso_previo)
    turma_futura = Turma.objects.create(
        treinamento=treinamento1,
        nome='Turma 2025.2 (Futura)',
        data_inicio=hoje + timedelta(days=7), # Inicia em 7 dias
        data_conclusao=hoje + timedelta(days=67)
    )

    # Turma que já começou (para testar draft)
    turma_iniciada = Turma.objects.create(
        treinamento=treinamento2,
        nome='Turma 2025.1 (Iniciada)',
        data_inicio=hoje - timedelta(days=10), # Começou há 10 dias
        data_conclusao=hoje + timedelta(days=50)
    )

    # Garante que o Admin existe e tem as permissões corretas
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

    # Garante que o Aluno de teste existe
    aluno, created = Aluno.objects.get_or_create(
        email='aluno@teste.com',
        defaults={
            'nome': 'João Silva',
            'telefone': '11999999999',
            'user': User.objects.create_user(username='aluno@teste.com', email='aluno@teste.com', password='Aluno123!')
        }
    )
    if not created and not hasattr(aluno, 'user'): # Se o aluno existia sem usuário por algum motivo
         user_aluno = User.objects.get_or_create(username='aluno@teste.com', email='aluno@teste.com', defaults={'password':'Aluno123!'})[0]
         aluno.user = user_aluno
         aluno.save()

    # Matricula o aluno nas duas turmas
    Matricula.objects.get_or_create(turma=turma_futura, aluno=aluno)
    Matricula.objects.get_or_create(turma=turma_iniciada, aluno=aluno)

    # --- Recursos para Turma FUTURA ---
    # 1. Vídeo com acesso prévio (deve aparecer)
    Recurso.objects.create(
        turma=turma_futura,
        tipo='VIDEO',
        acesso_previo=True,
        draft=False,
        nome='Introdução ao Django (Prévia)',
        descricao='Video introdutório liberado antes do início.',
        video_url='https://www.youtube.com/watch?v=dQw4w9WgXcQ' # Link de exemplo
    )
    # 2. PDF sem acesso prévio (NÃO deve aparecer)
    pdf_content = b'%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Count 1/Kids[3 0 R]>>endobj\n3 0 obj<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R/Resources<<>>>>endobj\nxref\n0 4\n0000000000 65535 f \n0000000010 00000 n \n0000000057 00000 n \n0000000105 00000 n \ntrailer<</Size 4/Root 1 0 R>>\nstartxref\n178\n%%EOF'
    pdf_file = ContentFile(pdf_content, name='documento_bloqueado.pdf')
    Recurso.objects.create(
        turma=turma_futura,
        tipo='PDF',
        acesso_previo=False,
        draft=False,
        nome='Documentação Oficial (Bloqueada)',
        descricao='Guia de referência (só após início).',
        arquivo=pdf_file
    )
    # 3. ZIP com acesso prévio (deve aparecer)
    zip_content = b'PK\x05\x06\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00' # Empty zip file
    zip_file = ContentFile(zip_content, name='material_previo.zip')
    Recurso.objects.create(
        turma=turma_futura,
        tipo='ZIP',
        acesso_previo=True,
        draft=False,
        nome='Material Complementar (Prévia)',
        descricao='Arquivos extras liberados.',
        arquivo=zip_file
    )

    # --- Recursos para Turma INICIADA ---
    # 4. Vídeo não-draft (deve aparecer)
    Recurso.objects.create(
        turma=turma_iniciada,
        tipo='VIDEO',
        acesso_previo=False,
        draft=False,
        nome='Hooks em React',
        descricao='Video sobre hooks disponível.',
        video_url='https://www.youtube.com/watch?v=TNhaISOUy6Q' # Link de exemplo
    )
    # 5. PDF draft (NÃO deve aparecer)
    pdf_file_draft = ContentFile(pdf_content, name='rascunho.pdf')
    Recurso.objects.create(
        turma=turma_iniciada,
        tipo='PDF',
        acesso_previo=False,
        draft=True, # Marcado como draft
        nome='Artigo Avançado (Rascunho)',
        descricao='Em revisão, não visível para alunos.',
        arquivo=pdf_file_draft
    )
     # 6. PDF não-draft (deve aparecer)
    pdf_file_publicado = ContentFile(pdf_content, name='guia_componentes.pdf')
    Recurso.objects.create(
        turma=turma_iniciada,
        tipo='PDF',
        acesso_previo=False,
        draft=False, # Não é draft
        nome='Guia de Componentes React',
        descricao='Documento PDF disponível.',
        arquivo=pdf_file_publicado
    )