from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from gamelog.views import Login, Home, Logout, Registro

urlpatterns = [
    path('', Login.as_view(), name='index'),
    path('home/', Home.as_view(), name='home'),
    path('logout/', Logout.as_view(), name='logout'),
    path('registro/', Registro.as_view(), name='registro'),

    path('admin/', admin.site.urls),
    path('jogos/', include('jogos.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
