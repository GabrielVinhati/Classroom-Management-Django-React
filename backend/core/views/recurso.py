from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from ..filters import RecursoFilter
from ..models import Recurso
from ..permissions import IsAdmin, RecursoAccessPermission
from ..serializers.recurso import RecursoDownloadSerializer, RecursoReadSerializer, RecursoSerializer


class RecursoViewSet(ModelViewSet):
    queryset = Recurso.objects.select_related('turma__treinamento').all()
    serializer_class = RecursoSerializer
    permission_classes = [IsAdmin]
    filterset_class = RecursoFilter

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return RecursoReadSerializer
        return RecursoSerializer

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        recurso = self.get_object()
        if recurso.arquivo:
            return Response(RecursoDownloadSerializer({
                'url': recurso.arquivo.url,
                'tipo': recurso.tipo
            }).data)
        return Response({'error': 'Recurso sem arquivo'}, status=status.HTTP_404_NOT_FOUND)


class RecursoDownloadView(APIView):
    permission_classes = [RecursoAccessPermission]

    def get(self, request, recurso_id):
        from django.http import FileResponse, Http404
        try:
            recurso = Recurso.objects.get(id=recurso_id)
            self.check_object_permissions(request, recurso)

            if not recurso.arquivo:
                raise Http404("Recurso sem arquivo")

            response = FileResponse(recurso.arquivo.open(), content_type='application/octet-stream')
            response['Content-Disposition'] = f'attachment; filename="{recurso.arquivo.name}"'
            return response
        except Recurso.DoesNotExist:
            raise Http404("Recurso não encontrado")

