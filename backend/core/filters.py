import django_filters

from .models import Recurso, Turma


class TurmaFilter(django_filters.FilterSet):
    treinamento = django_filters.NumberFilter(field_name='treinamento__id')
    data_inicio_min = django_filters.DateFilter(field_name='data_inicio', lookup_expr='gte')
    data_inicio_max = django_filters.DateFilter(field_name='data_inicio', lookup_expr='lte')

    class Meta:
        model = Turma
        fields = ['treinamento']


class RecursoFilter(django_filters.FilterSet):
    turma = django_filters.NumberFilter(field_name='turma__id')
    tipo = django_filters.ChoiceFilter(choices=[
        ('VIDEO', 'Vídeo'),
        ('PDF', 'PDF'),
        ('ZIP', 'ZIP'),
    ])

    class Meta:
        model = Recurso
        fields = ['turma', 'tipo']

