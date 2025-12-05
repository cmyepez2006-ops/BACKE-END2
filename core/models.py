"""
Modelos base del sistema de gestión
Definición de entidades principales del sistema
"""
from django.db import models
from django.core.validators import MinValueValidator, EmailValidator
from django.utils import timezone


class UsuarioSistema(models.Model):
    """Modelo de usuario del sistema con roles y permisos"""
    
    ROLES = (
        ('admin', 'Administrador'),
        ('gerente', 'Gerente'),
        ('vendedor', 'Vendedor'),
        ('cliente', 'Cliente'),
    )
    
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    rol = models.CharField(max_length=20, choices=ROLES, default='cliente')
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Usuario del Sistema'
        verbose_name_plural = 'Usuarios del Sistema'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['rol']),
        ]
    
    def __str__(self):
        return f"{self.nombre} ({self.get_rol_display()})"


class Cliente(models.Model):
    """Modelo de clientes del sistema"""
    
    TIPOS = (
        ('individual', 'Persona Individual'),
        ('empresa', 'Empresa'),
    )
    
    id = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=20, choices=TIPOS, default='individual')
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    telefono = models.CharField(max_length=20, blank=True)
    direccion = models.TextField()
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=100, default='Colombia')
    codigo_postal = models.CharField(max_length=20, blank=True)
    cedula_ruc = models.CharField(max_length=50, unique=True)
    
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['cedula_ruc']),
            models.Index(fields=['tipo']),
        ]
    
    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_display()})"


class Producto(models.Model):
    """Modelo de productos disponibles"""
    
    ESTADOS = (
        ('disponible', 'Disponible'),
        ('agotado', 'Agotado'),
        ('discontinuado', 'Discontinuado'),
    )
    
    id = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    stock = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)]
    )
    stock_minimo = models.IntegerField(
        default=5,
        validators=[MinValueValidator(0)]
    )
    estado = models.CharField(max_length=20, choices=ESTADOS, default='disponible')
    imagen = models.FileField(upload_to='productos/', null=True, blank=True)
    
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['nombre']
        indexes = [
            models.Index(fields=['codigo']),
            models.Index(fields=['estado']),
            models.Index(fields=['activo']),
        ]
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
    
    def esta_disponible(self):
        return self.estado == 'disponible' and self.stock > 0


class Orden(models.Model):
    """Modelo de órdenes de compra"""
    
    ESTADOS = (
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('enviada', 'Enviada'),
        ('entregada', 'Entregada'),
        ('cancelada', 'Cancelada'),
    )
    
    id = models.AutoField(primary_key=True)
    numero_orden = models.CharField(max_length=50, unique=True)
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='ordenes'
    )
    usuario = models.ForeignKey(
        UsuarioSistema,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ordenes_creadas'
    )
    
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )
    impuesto = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )
    
    notas = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_entrega_estimada = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Orden'
        verbose_name_plural = 'Órdenes'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['numero_orden']),
            models.Index(fields=['estado']),
            models.Index(fields=['cliente']),
            models.Index(fields=['fecha_creacion']),
        ]
    
    def __str__(self):
        return f"Orden {self.numero_orden} - {self.cliente.nombre}"
    
    def calcular_total(self):
        """Calcula el total de la orden basado en sus items"""
        subtotal = sum(
            item.cantidad * item.precio_unitario
            for item in self.items.all()
        )
        self.total = subtotal + self.impuesto
        return self.total


class DetalleOrden(models.Model):
    """Modelo para los detalles (items) de una orden"""
    
    id = models.AutoField(primary_key=True)
    orden = models.ForeignKey(
        Orden,
        on_delete=models.CASCADE,
        related_name='items'
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )
    cantidad = models.IntegerField(
        validators=[MinValueValidator(1)]
    )
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Detalle de Orden'
        verbose_name_plural = 'Detalles de Orden'
        indexes = [
            models.Index(fields=['orden']),
        ]
    
    def __str__(self):
        return f"{self.producto.nombre} x{self.cantidad}"
    
    def calcular_subtotal(self):
        """Calcula el subtotal del item"""
        self.subtotal = self.cantidad * self.precio_unitario
        return self.subtotal


class LogEventos(models.Model):
    """Modelo para registrar eventos del sistema (desde Kafka)"""
    
    TIPOS = (
        ('cliente_creado', 'Cliente Creado'),
        ('cliente_actualizado', 'Cliente Actualizado'),
        ('producto_creado', 'Producto Creado'),
        ('producto_actualizado', 'Producto Actualizado'),
        ('orden_creada', 'Orden Creada'),
        ('orden_actualizada', 'Orden Actualizada'),
        ('orden_completada', 'Orden Completada'),
        ('error', 'Error'),
    )
    
    ESTADOS = (
        ('procesado', 'Procesado'),
        ('error', 'Error'),
        ('pendiente', 'Pendiente'),
    )
    
    id = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=50, choices=TIPOS)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='procesado')
    datos = models.JSONField()
    mensaje = models.TextField(blank=True)
    error_mensaje = models.TextField(blank=True, null=True)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_procesamiento = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Log de Eventos'
        verbose_name_plural = 'Logs de Eventos'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['tipo']),
            models.Index(fields=['estado']),
            models.Index(fields=['fecha_creacion']),
        ]
    
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.fecha_creacion}"
