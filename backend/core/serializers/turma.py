from rest_framework import serializers

from ..models import Turma
from .treino import TreinamentoSerializer


class TurmaSerializer(serializers.ModelSerializer):
    treinamento_detail = TreinamentoSerializer(source='treinamento', read_only=True)

    class Meta:
        model = Turma
        fields = '__all__'


class TurmaReadSerializer(serializers.ModelSerializer):
    treinamento_nome = serializers.CharField(source='treinamento.nome', read_only=True)

    class Meta:
        model = Turma
        fields = ['id', 'treinamento_nome', 'nome', 'data_inicio', 'data_conclusao', 'link_acesso']

