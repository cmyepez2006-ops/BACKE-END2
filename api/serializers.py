"""
Serializers para la API REST
"""
from rest_framework import serializers
from core.models import Cliente, Producto, Orden, DetalleOrden, LogEventos


class ClienteSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Cliente"""
    
    class Meta:
        model = Cliente
        fields = [
            'id', 'tipo', 'nombre', 'email', 'telefono', 'direccion',
            'ciudad', 'pais', 'codigo_postal', 'cedula_ruc', 'activo',
            'fecha_creacion', 'fecha_actualizacion'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion']


class ProductoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Producto"""
    
    class Meta:
        model = Producto
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 'precio',
            'stock', 'stock_minimo', 'estado', 'imagen', 'activo',
            'fecha_creacion', 'fecha_actualizacion'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion']


class DetalleOrdenSerializer(serializers.ModelSerializer):
    """Serializer para el modelo DetalleOrden"""
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)
    
    class Meta:
        model = DetalleOrden
        fields = [
            'id', 'producto', 'producto_nombre', 'cantidad',
            'precio_unitario', 'subtotal', 'fecha_creacion'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'subtotal']


class OrdenDetailSerializer(serializers.ModelSerializer):
    """Serializer detallado para órdenes con items"""
    items = DetalleOrdenSerializer(many=True, read_only=True)
    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    usuario_nombre = serializers.CharField(source='usuario.nombre', read_only=True)
    
    class Meta:
        model = Orden
        fields = [
            'id', 'numero_orden', 'cliente', 'cliente_nombre', 'usuario',
            'usuario_nombre', 'estado', 'total', 'impuesto', 'notas',
            'items', 'fecha_creacion', 'fecha_actualizacion', 'fecha_entrega_estimada'
        ]
        read_only_fields = ['id', 'numero_orden', 'total', 'fecha_creacion', 'fecha_actualizacion']


class OrdenSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Orden (lista)"""
    cliente_nombre = serializers.CharField(source='cliente.nombre', read_only=True)
    items_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Orden
        fields = [
            'id', 'numero_orden', 'cliente', 'cliente_nombre', 'estado',
            'total', 'items_count', 'fecha_creacion'
        ]
        read_only_fields = ['id', 'numero_orden', 'total', 'fecha_creacion']
    
    def get_items_count(self, obj):
        return obj.items.count()


class LogEventosSerializer(serializers.ModelSerializer):
    """Serializer para el modelo LogEventos"""
    
    class Meta:
        model = LogEventos
        fields = [
            'id', 'tipo', 'estado', 'datos', 'mensaje',
            'error_mensaje', 'fecha_creacion', 'fecha_procesamiento'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'fecha_procesamiento']
