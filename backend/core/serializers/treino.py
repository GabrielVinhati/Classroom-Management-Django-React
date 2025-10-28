from rest_framework import serializers

from ..models import Treinamento


class TreinamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treinamento
        fields = '__all__'


class TreinamentoReadSerializer(serializers.ModelSerializer):
    turmas_count = serializers.IntegerField(source='turmas.count', read_only=True)

    class Meta:
        model = Treinamento
        fields = ['id', 'nome', 'descricao', 'turmas_count']

