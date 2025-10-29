# Cole o conteúdo completo de backend/core/views/turma.py aqui
from rest_framework import viewsets

from ..filters import TurmaFilter
from ..models import Turma
from ..permissions import IsAdmin
from ..serializers.turma import TurmaReadSerializer, TurmaSerializer


class TurmaViewSet(viewsets.ModelViewSet):
    queryset = Turma.objects.select_related('treinamento').all()
    serializer_class = TurmaSerializer
    permission_classes = [IsAdmin]
    filterset_class = TurmaFilter

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return TurmaReadSerializer
        return TurmaSerializer