from django.contrib.auth import get_user_model
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from ..models import Aluno
from ..permissions import IsAdmin, IsAdminOrReadOwn
from ..serializers.aluno import AlunoCreateSerializer, AlunoReadSerializer, AlunoSerializer

User = get_user_model()


class AlunoViewSet(viewsets.ModelViewSet):
    queryset = Aluno.objects.select_related('user').all()
    serializer_class = AlunoSerializer
    permission_classes = [IsAdminOrReadOwn]

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve', 'me']:
            return AlunoReadSerializer
        if self.action == 'create':
            return AlunoCreateSerializer
        return AlunoSerializer

    def get_queryset(self):
        if self.request.user.is_staff:
            return self.queryset
        return self.queryset.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        from ..services import criar_aluno_com_usuario
        email = serializer.validated_data['email']
        password = request.data.get('password', 'Aluno123!')
        nome = serializer.validated_data['nome']
        telefone = serializer.validated_data.get('telefone', '')

        aluno = criar_aluno_com_usuario(email, password, nome, telefone)

        if aluno:
            headers = self.get_success_headers(serializer.data)
            return Response(AlunoReadSerializer(aluno).data, status=status.HTTP_201_CREATED, headers=headers)
        
        return Response({'error': 'Email já cadastrado'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get', 'put'])
    def me(self, request):
        try:
            aluno = Aluno.objects.get(user=request.user)
            if request.method == 'PUT':
                serializer = AlunoSerializer(aluno, data=request.data, partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            serializer = AlunoReadSerializer(aluno)
            return Response(serializer.data)
        except Aluno.DoesNotExist:
            return Response({'error': 'Aluno não encontrado'}, status=status.HTTP_404_NOT_FOUND)