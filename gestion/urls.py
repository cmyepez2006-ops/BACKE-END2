"""
URLs para la app de Gestión (CRUD)
"""
from django.urls import path
from django.views.generic import TemplateView
from gestion import views

urlpatterns = [
    # Home
    path('', views.HomeView.as_view(), name='home'),
    
    # Clientes
    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path('clientes/crear/', views.crear_cliente, name='crear_cliente'),
    path('clientes/<int:pk>/', views.detalle_cliente, name='detalle_cliente'),
    path('clientes/<int:pk>/editar/', views.editar_cliente, name='editar_cliente'),
    path('clientes/<int:pk>/eliminar/', views.eliminar_cliente, name='eliminar_cliente'),
    
    # Productos
    path('productos/', views.listar_productos, name='listar_productos'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/<int:pk>/', views.detalle_producto, name='detalle_producto'),
    path('productos/<int:pk>/editar/', views.editar_producto, name='editar_producto'),
    path('productos/<int:pk>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
    
    # Órdenes
    path('ordenes/', views.listar_ordenes, name='listar_ordenes'),
    path('ordenes/crear/', views.crear_orden, name='crear_orden'),
    path('ordenes/<int:pk>/', views.detalle_orden, name='detalle_orden'),
    path('ordenes/<int:pk>/editar/', views.editar_orden, name='editar_orden'),
    path('ordenes/<int:pk>/eliminar/', views.eliminar_orden, name='eliminar_orden'),
    path('ordenes/<int:orden_pk>/items/agregar/', views.agregar_item_orden, name='agregar_item_orden'),
    path('items/<int:item_pk>/eliminar/', views.eliminar_item_orden, name='eliminar_item_orden'),
]
