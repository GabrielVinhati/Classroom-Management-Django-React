from rest_framework import serializers

from ..models import Turma, Recurso


class RecursoPainelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recurso
        fields = ['id', 'tipo', 'nome', 'descricao', 'video_url', 'acesso_previo', 'draft']
        read_only_fields = fields


class TurmaPainelSerializer(serializers.ModelSerializer):
    recursos = RecursoPainelSerializer(many=True, read_only=True)
    treinamento_nome = serializers.CharField(source='treinamento.nome', read_only=True)

    class Meta:
        model = Turma
        fields = ['id', 'treinamento_nome', 'nome', 'data_inicio', 'data_conclusao', 'link_acesso', 'recursos']


class PainelSerializer(serializers.Serializer):
    turmas = TurmaPainelSerializer(many=True)

