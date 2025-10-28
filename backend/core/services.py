from django.contrib.auth import get_user_model

from .models import Aluno

User = get_user_model()


def criar_aluno_com_usuario(email, password, nome, telefone=''):
    if User.objects.filter(email=email).exists():
        return None

    user = User.objects.create_user(username=email, email=email, password=password)
    aluno = Aluno.objects.create(user=user, nome=nome, email=email, telefone=telefone)
    return aluno

