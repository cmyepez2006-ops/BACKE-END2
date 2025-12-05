from django.contrib import admin
from django.contrib.auth.models import User
from .models import UsuarioSistema, Cliente, Producto, Orden, DetalleOrden, LogEventos


@admin.register(UsuarioSistema)
class UsuarioSistemaAdmin(admin.ModelAdmin):
	list_display = ('nombre', 'email', 'rol', 'activo', 'fecha_creacion')
	list_filter = ('rol', 'activo', 'fecha_creacion')
	search_fields = ('nombre', 'email')
	ordering = ('-fecha_creacion',)
	fieldsets = (
		('Información Personal', {
			'fields': ('nombre', 'email', 'rol')
		}),
		('Estado', {
			'fields': ('activo',)
		}),
		('Metadatos', {
			'fields': ('fecha_creacion', 'fecha_actualizacion'),
			'classes': ('collapse',)
		}),
	)
	readonly_fields = ('fecha_creacion', 'fecha_actualizacion')


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
	list_display = ('nombre', 'email', 'telefono', 'ciudad', 'activo')
	list_filter = ('activo', 'tipo', 'ciudad')
	search_fields = ('nombre', 'email', 'telefono')
	ordering = ('-fecha_creacion',)
	fieldsets = (
		('Información de Contacto', {
			'fields': ('nombre', 'email', 'telefono', 'tipo')
		}),
		('Dirección', {
			'fields': ('direccion', 'ciudad', 'codigo_postal', 'pais')
		}),
		('Identificación', {
			'fields': ('cedula_ruc',)
		}),
		('Estado', {
			'fields': ('activo',)
		}),
		('Metadatos', {
			'fields': ('fecha_creacion', 'fecha_actualizacion'),
			'classes': ('collapse',)
		}),
	)
	readonly_fields = ('fecha_creacion', 'fecha_actualizacion')


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
	list_display = ('nombre', 'codigo', 'precio', 'stock', 'activo')
	list_filter = ('activo', 'estado', 'fecha_creacion')
	search_fields = ('nombre', 'codigo', 'descripcion')
	ordering = ('-fecha_creacion',)
	fieldsets = (
		('Información del Producto', {
			'fields': ('nombre', 'codigo', 'descripcion')
		}),
		('Precios y Stock', {
			'fields': ('precio', 'stock', 'stock_minimo')
		}),
		('Estado', {
			'fields': ('estado', 'activo')
		}),
		('Archivo', {
			'fields': ('imagen',),
			'classes': ('collapse',)
		}),
		('Metadatos', {
			'fields': ('fecha_creacion', 'fecha_actualizacion'),
			'classes': ('collapse',)
		}),
	)
	readonly_fields = ('fecha_creacion', 'fecha_actualizacion')


@admin.register(Orden)
class OrdenAdmin(admin.ModelAdmin):
	list_display = ('numero_orden', 'cliente', 'fecha_creacion', 'estado', 'total')
	list_filter = ('estado', 'fecha_creacion')
	search_fields = ('numero_orden', 'cliente__nombre')
	ordering = ('-fecha_creacion',)
	fieldsets = (
		('Información de la Orden', {
			'fields': ('numero_orden', 'cliente', 'usuario')
		}),
		('Totales', {
			'fields': ('total', 'impuesto')
		}),
		('Estimación', {
			'fields': ('fecha_entrega_estimada',)
		}),
		('Estado', {
			'fields': ('estado', 'notas')
		}),
		('Metadatos', {
			'fields': ('fecha_creacion', 'fecha_actualizacion'),
			'classes': ('collapse',)
		}),
	)
	readonly_fields = ('fecha_creacion', 'fecha_actualizacion')


@admin.register(DetalleOrden)
class DetalleOrdenAdmin(admin.ModelAdmin):
	list_display = ('orden', 'producto', 'cantidad', 'precio_unitario', 'subtotal')
	list_filter = ('orden__fecha_creacion',)
	search_fields = ('orden__numero_orden', 'producto__nombre')
	ordering = ('-orden__fecha_creacion',)
	readonly_fields = ('subtotal', 'fecha_creacion')
	fieldsets = (
		('Relaciones', {
			'fields': ('orden', 'producto')
		}),
		('Cantidad y Precios', {
			'fields': ('cantidad', 'precio_unitario', 'subtotal')
		}),
		('Metadatos', {
			'fields': ('fecha_creacion',),
			'classes': ('collapse',)
		}),
	)


@admin.register(LogEventos)
class LogEventosAdmin(admin.ModelAdmin):
	list_display = ('tipo', 'estado', 'fecha_creacion', 'mensaje')
	list_filter = ('tipo', 'estado', 'fecha_creacion')
	search_fields = ('mensaje', 'error_mensaje')
	ordering = ('-fecha_creacion',)
	readonly_fields = ('fecha_creacion', 'fecha_procesamiento', 'datos')
	fieldsets = (
		('Información del Evento', {
			'fields': ('tipo', 'estado', 'mensaje')
		}),
		('Datos', {
			'fields': ('datos',)
		}),
		('Errores', {
			'fields': ('error_mensaje',),
			'classes': ('collapse',)
		}),
		('Metadatos', {
			'fields': ('fecha_creacion', 'fecha_procesamiento'),
			'classes': ('collapse',)
		}),
	)


# Registrar User por defecto de Django si no está customizado
try:
	admin.site.unregister(User)
except admin.sites.NotRegistered:
	pass
