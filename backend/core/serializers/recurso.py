from rest_framework import serializers

from ..models import Recurso


class RecursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recurso
        fields = '__all__'
        read_only_fields = ['arquivo']

    def update(self, instance, validated_data):
        if 'arquivo' in validated_data:
            instance.arquivo = validated_data['arquivo']
        return super().update(instance, validated_data)


class RecursoReadSerializer(serializers.ModelSerializer):
    turma_nome = serializers.CharField(source='turma.nome', read_only=True)

    class Meta:
        model = Recurso
        fields = ['id', 'turma_nome', 'tipo', 'acesso_previo', 'draft', 'nome', 'descricao', 'video_url']
        read_only_fields = fields


class RecursoDownloadSerializer(serializers.Serializer):
    url = serializers.URLField()
    tipo = serializers.CharField()

