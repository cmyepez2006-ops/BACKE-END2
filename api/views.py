"""
Vistas de la API REST usando ViewSets de DRF
"""
import logging
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from core.models import Cliente, Producto, Orden, DetalleOrden, LogEventos
from api.serializers import (
    ClienteSerializer, ProductoSerializer, OrdenSerializer,
    OrdenDetailSerializer, DetalleOrdenSerializer, LogEventosSerializer
)
from eventos.productor import enviar_evento_kafka

logger = logging.getLogger('api')


class ClienteViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de Clientes con búsqueda y filtrado"""
    queryset = Cliente.objects.all().order_by('-fecha_creacion')
    serializer_class = ClienteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tipo', 'activo']
    search_fields = ['nombre', 'email', 'cedula_ruc']
    ordering_fields = ['fecha_creacion', 'nombre']
    
    def perform_create(self, serializer):
        """Al crear un cliente, enviar evento a Kafka"""
        cliente = serializer.save()
        logger.info(f"Cliente creado vía API: {cliente.id}")
        
        try:
            enviar_evento_kafka('clientes', {
                'tipo': 'cliente_creado',
                'cliente_id': cliente.id,
                'nombre': cliente.nombre,
                'email': cliente.email,
            })
        except Exception as e:
            logger.error(f"Error enviando evento a Kafka: {str(e)}")
    
    def perform_update(self, serializer):
        """Al actualizar un cliente, enviar evento a Kafka"""
        cliente = serializer.save()
        logger.info(f"Cliente actualizado vía API: {cliente.id}")
        
        try:
            enviar_evento_kafka('clientes', {
                'tipo': 'cliente_actualizado',
                'cliente_id': cliente.id,
                'nombre': cliente.nombre,
            })
        except Exception as e:
            logger.error(f"Error enviando evento a Kafka: {str(e)}")
    
    @action(detail=False, methods=['get'])
    def activos(self, request):
        """Obtener solo clientes activos"""
        clientes = self.queryset.filter(activo=True)
        serializer = self.get_serializer(clientes, many=True)
        return Response(serializer.data)


class ProductoViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de Productos"""
    queryset = Producto.objects.all().order_by('nombre')
    serializer_class = ProductoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado', 'activo']
    search_fields = ['nombre', 'codigo', 'descripcion']
    ordering_fields = ['precio', 'stock', 'nombre']
    
    def perform_create(self, serializer):
        """Al crear un producto, enviar evento a Kafka"""
        producto = serializer.save()
        logger.info(f"Producto creado vía API: {producto.id}")
        
        try:
            enviar_evento_kafka('productos', {
                'tipo': 'producto_creado',
                'producto_id': producto.id,
                'codigo': producto.codigo,
                'nombre': producto.nombre,
            })
        except Exception as e:
            logger.error(f"Error enviando evento a Kafka: {str(e)}")
    
    @action(detail=False, methods=['get'])
    def disponibles(self, request):
        """Obtener productos disponibles"""
        productos = self.queryset.filter(estado='disponible', stock__gt=0)
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def bajo_stock(self, request):
        """Obtener productos con stock bajo"""
        productos = self.queryset.filter(stock__lte=models.F('stock_minimo'))
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)


class OrdenViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de Órdenes"""
    queryset = Orden.objects.all().order_by('-fecha_creacion')
    serializer_class = OrdenSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado', 'cliente']
    search_fields = ['numero_orden', 'cliente__nombre']
    ordering_fields = ['fecha_creacion', 'total']
    
    def get_serializer_class(self):
        """Usar serializer detallado para retrieve"""
        if self.action == 'retrieve':
            return OrdenDetailSerializer
        return OrdenSerializer
    
    def perform_create(self, serializer):
        """Al crear una orden, generar número único y enviar evento"""
        from datetime import datetime
        orden = serializer.save()
        orden.numero_orden = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        orden.save()
        logger.info(f"Orden creada vía API: {orden.id}")
        
        try:
            enviar_evento_kafka('ordenes', {
                'tipo': 'orden_creada',
                'orden_id': orden.id,
                'numero_orden': orden.numero_orden,
                'cliente_id': orden.cliente.id,
            })
        except Exception as e:
            logger.error(f"Error enviando evento a Kafka: {str(e)}")
    
    @action(detail=True, methods=['post'])
    def agregar_item(self, request, pk=None):
        """Agregar item a una orden"""
        orden = self.get_object()
        serializer = DetalleOrdenSerializer(data=request.data)
        
        if serializer.is_valid():
            item = serializer.save(orden=orden)
            item.calcular_subtotal()
            item.save()
            
            # Recalcular total
            orden.calcular_total()
            orden.save()
            
            logger.info(f"Item agregado a orden {orden.id} vía API")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def items(self, request, pk=None):
        """Obtener items de una orden"""
        orden = self.get_object()
        items = orden.items.all()
        serializer = DetalleOrdenSerializer(items, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def pendientes(self, request):
        """Obtener órdenes pendientes"""
        ordenes = self.queryset.filter(estado='pendiente')
        serializer = self.get_serializer(ordenes, many=True)
        return Response(serializer.data)


class LogEventosViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet de solo lectura para logs de eventos"""
    queryset = LogEventos.objects.all().order_by('-fecha_creacion')
    serializer_class = LogEventosSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tipo', 'estado']
    ordering_fields = ['fecha_creacion']
    
    @action(detail=False, methods=['get'])
    def errores(self, request):
        """Obtener solo logs de error"""
        logs = self.queryset.filter(estado='error')
        serializer = self.get_serializer(logs, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recientes(self, request):
        """Obtener últimos 100 logs"""
        logs = self.queryset[:100]
        serializer = self.get_serializer(logs, many=True)
        return Response(serializer.data)
