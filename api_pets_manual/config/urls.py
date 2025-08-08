
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# GARANTA QUE ESTAS IMPORTAÇÕES ESTEJAM AQUI
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    # Rota do Admin (já estava aí)
    path('admin/', admin.site.urls),
    
    # Rota da sua API de Pets (já estava aí)
    path('api/', include('pets.urls')),

    # ROTAS DA DOCUMENTAÇÃO (VERIFIQUE SE ELAS ESTÃO AQUI)
    # ----------------------------------------------------
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

# Configuração para servir arquivos de mídia durante o desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
