from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from gamelog.views import Login, Home, Logout, Registro
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from jogos.api_views import JogoViewSet
from jogos.api_views import JogoViewSet, RegistroAPIView

# Configuração do Router da API
router = DefaultRouter()
router.register(r'jogos', JogoViewSet, basename='api-jogos')

urlpatterns = [
    path('', Login.as_view(), name='index'),
    path('home/', Home.as_view(), name='home'),
    path('logout/', Logout.as_view(), name='logout'),
    path('registro/', Registro.as_view(), name='registro'),

    path('admin/', admin.site.urls),
    path('jogos/', include('jogos.urls')),

    # Rotas da API
    path('api/', include(router.urls)), # Todas as rotas JSON de jogos
    path('api/token/', obtain_auth_token, name='api_token_auth'), # Endpoint onde o Ionic fará Login
    path('api/registro/', RegistroAPIView.as_view(), name='api_registro'), # Endpoint para registro de novos usuários
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
