from django.contrib import admin
from django.urls import path, include
from django.conf import settings # <--- Novo import
from django.conf.urls.static import static # <--- Novo import

urlpatterns = [
    path("admin/", admin.site.urls),
    path("usuarios/", include('usuarios.urls')),
    path("", include('solicitacoes.urls')),
]

# Configuração para exibir as imagens na pasta /media/
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)