from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views.auth import me
from .views.aluno import AlunoViewSet
from .views.matricula import MatriculaViewSet
from .views.painel import painel_aluno
from .views.recurso import RecursoDownloadView, RecursoViewSet
from .views.treino import TreinamentoViewSet
from .views.turma import TurmaViewSet

router = DefaultRouter()
router.register(r'treinamentos', TreinamentoViewSet, basename='treinamento')
router.register(r'turmas', TurmaViewSet, basename='turma')
router.register(r'recursos', RecursoViewSet, basename='recurso')
router.register(r'alunos', AlunoViewSet, basename='aluno')
router.register(r'matriculas', MatriculaViewSet, basename='matricula')

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/me/', me, name='me'),
    path('painel/', painel_aluno, name='painel'),
    path('downloads/recurso/<int:recurso_id>/', RecursoDownloadView.as_view(), name='recurso_download'),
    path('', include(router.urls)),
]

