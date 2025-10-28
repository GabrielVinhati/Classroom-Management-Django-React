from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    user = request.user
    data = {
        'id': user.id,
        'email': user.email,
        'is_staff': user.is_staff,
        'nome': user.username,
    }
    try:
        from ..models import Aluno
        aluno = Aluno.objects.get(user=user)
        data['nome'] = aluno.nome
    except:
        pass
    return Response(data)
