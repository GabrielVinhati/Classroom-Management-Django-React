from rest_framework import viewsets

from ..models import Treinamento
from ..permissions import IsAdmin
from ..serializers.treino import TreinamentoReadSerializer, TreinamentoSerializer


class TreinamentoViewSet(viewsets.ModelViewSet):
    queryset = Treinamento.objects.all()
    serializer_class = TreinamentoSerializer
    permission_classes = [IsAdmin]

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return TreinamentoReadSerializer
        return TreinamentoSerializer

