"""
URL configuration para sistema_config
Rutas principales del proyecto incluyendo admin, API, CRUD y documentación
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from gestion import views as gestion_views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # API REST Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    
    # API REST
    path('api/', include('api.urls')),
    
    # CRUD
    path('', include('gestion.urls')),
]

# Servir archivos estáticos y media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Manejadores de errores personalizados
handler400 = 'gestion.views.error_400'
handler403 = 'gestion.views.error_403'
handler404 = 'gestion.views.error_404'
handler500 = 'gestion.views.error_500'
