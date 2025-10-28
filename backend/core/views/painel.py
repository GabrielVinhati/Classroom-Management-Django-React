from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from ..selectors import get_painel_dados, get_aluno_by_user
from ..serializers.painel import PainelSerializer, TurmaPainelSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def painel_aluno(request):
    if request.user.is_staff:
        return Response({'error': 'Admins devem acessar o painel administrativo em /admin/'}, status=403)
    
    aluno = get_aluno_by_user(request.user)
    if not aluno:
        return Response({'error': 'Aluno não encontrado'}, status=404)

    dados = get_painel_dados(aluno)
    turmas_data = []

    for item in dados:
        turma_serializer = TurmaPainelSerializer(item['turma'])
        recurso_data = [{'id': r.id, 'tipo': r.tipo, 'nome': r.nome, 'descricao': r.descricao,
                         'video_url': r.video_url, 'acesso_previo': r.acesso_previo, 'draft': r.draft}
                        for r in item['recursos']]
        turma_data = turma_serializer.data
        turma_data['recursos'] = recurso_data
        turmas_data.append(turma_data)

    return Response({'turmas': turmas_data})

