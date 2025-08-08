from rest_framework.routers import DefaultRouter
from django.urls import path, include

from .views import (
    AnimalViewSet,
    EspecieViewSet,
    RacaViewSet,
    ClienteViewSet,
    TransacaoViewSet,
    DocumentoViewSet,
    ImagemAnimalViewSet
)

router = DefaultRouter()

router.register(r'animais', AnimalViewSet, basename='animal')
router.register(r'especies', EspecieViewSet, basename='especie')
router.register(r'racas', RacaViewSet, basename='raca')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'transacoes', TransacaoViewSet, basename='transacao')
router.register(r'documentos', DocumentoViewSet, basename='documento')
router.register(r'imagens', ImagemAnimalViewSet, basename='imagem')

urlpatterns = router.urls + [
    path('chaining/', include('smart_selects.urls')),
]