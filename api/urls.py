"""
URLs para la API REST
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api import views

# Crear router para viewsets
router = DefaultRouter()
router.register(r'clientes', views.ClienteViewSet, basename='cliente')
router.register(r'productos', views.ProductoViewSet, basename='producto')
router.register(r'ordenes', views.OrdenViewSet, basename='orden')
router.register(r'logs', views.LogEventosViewSet, basename='log')

urlpatterns = [
    path('', include(router.urls)),
]
