from rest_framework import serializers

from ..models import Matricula


class MatriculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matricula
        fields = '__all__'


class MatriculaReadSerializer(serializers.ModelSerializer):
    turma_nome = serializers.CharField(source='turma.nome', read_only=True)
    turma_data_inicio = serializers.DateField(source='turma.data_inicio', read_only=True)
    turma_data_conclusao = serializers.DateField(source='turma.data_conclusao', read_only=True)
    aluno_nome = serializers.CharField(source='aluno.nome', read_only=True)
    aluno_email = serializers.EmailField(source='aluno.email', read_only=True)
    treinamento_nome = serializers.CharField(source='turma.treinamento.nome', read_only=True)

    class Meta:
        model = Matricula
        fields = ['id', 'turma', 'aluno', 'turma_nome', 'turma_data_inicio', 'turma_data_conclusao',
                  'aluno_nome', 'aluno_email', 'treinamento_nome']

