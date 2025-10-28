from rest_framework import viewsets

from ..models import Matricula
from ..permissions import IsAdmin
from ..serializers.matricula import MatriculaReadSerializer, MatriculaSerializer


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.select_related('aluno', 'turma__treinamento').all()
    serializer_class = MatriculaSerializer
    permission_classes = [IsAdmin]

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return MatriculaReadSerializer
        return MatriculaSerializer

    def get_queryset(self):
        return self.queryset

