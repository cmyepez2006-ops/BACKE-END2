"""
Vistas para el CRUD del sistema de gestión
"""
import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages
from django.db.models import Q
from django.views.generic import TemplateView
from django.http import JsonResponse, HttpResponse
from core.models import Cliente, Producto, Orden, DetalleOrden, LogEventos
from gestion.forms import (
    ClienteForm, ProductoForm, OrdenForm, DetalleOrdenForm, BusquedaForm
)
from eventos.productor import enviar_evento_kafka

logger = logging.getLogger('gestion')


class HomeView(TemplateView):
    """Vista principal del sistema"""
    template_name = 'gestion/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_clientes'] = Cliente.objects.filter(activo=True).count()
        context['total_productos'] = Producto.objects.filter(activo=True).count()
        context['total_ordenes'] = Orden.objects.count()
        context['ordenes_pendientes'] = Orden.objects.filter(estado='pendiente').count()
        return context


# ============================================================================
# CLIENTES - CRUD
# ============================================================================

def listar_clientes(request):
    """Listar clientes con búsqueda y paginación"""
    clientes_list = Cliente.objects.all().order_by('-fecha_creacion')
    
    # Búsqueda
    buscar = request.GET.get('buscar', '')
    if buscar:
        clientes_list = clientes_list.filter(
            Q(nombre__icontains=buscar) |
            Q(email__icontains=buscar) |
            Q(cedula_ruc__icontains=buscar)
        )
    
    # Filtro por tipo
    tipo = request.GET.get('tipo', '')
    if tipo:
        clientes_list = clientes_list.filter(tipo=tipo)
    
    # Paginación
    paginator = Paginator(clientes_list, 10)
    page = request.GET.get('page')
    try:
        clientes = paginator.page(page)
    except PageNotAnInteger:
        clientes = paginator.page(1)
    except EmptyPage:
        clientes = paginator.page(paginator.num_pages)
    
    logger.info(f"Listar clientes - Resultados: {paginator.count}")
    
    return render(request, 'gestion/clientes/listar.html', {
        'clientes': clientes,
        'buscar': buscar,
        'tipo': tipo,
    })


def crear_cliente(request):
    """Crear nuevo cliente"""
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente = form.save()
            
            # Enviar evento a Kafka
            try:
                enviar_evento_kafka('clientes', {
                    'tipo': 'cliente_creado',
                    'cliente_id': cliente.id,
                    'nombre': cliente.nombre,
                    'email': cliente.email,
                    'cedula_ruc': cliente.cedula_ruc,
                })
            except Exception as e:
                logger.error(f"Error enviando evento a Kafka: {str(e)}")
            
            messages.success(request, f'Cliente {cliente.nombre} creado exitosamente')
            logger.info(f"Cliente creado: {cliente.id} - {cliente.nombre}")
            return redirect('listar_clientes')
        else:
            logger.warning(f"Errores en formulario de cliente: {form.errors}")
    else:
        form = ClienteForm()
    
    return render(request, 'gestion/clientes/crear.html', {'form': form})


def detalle_cliente(request, pk):
    """Ver detalle de un cliente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    ordenes = cliente.ordenes.all().order_by('-fecha_creacion')[:10]
    
    logger.info(f"Detalle cliente: {cliente.id}")
    
    return render(request, 'gestion/clientes/detalle.html', {
        'cliente': cliente,
        'ordenes': ordenes,
    })


def editar_cliente(request, pk):
    """Editar cliente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            cliente = form.save()
            
            # Enviar evento a Kafka
            try:
                enviar_evento_kafka('clientes', {
                    'tipo': 'cliente_actualizado',
                    'cliente_id': cliente.id,
                    'nombre': cliente.nombre,
                })
            except Exception as e:
                logger.error(f"Error enviando evento a Kafka: {str(e)}")
            
            messages.success(request, 'Cliente actualizado exitosamente')
            logger.info(f"Cliente actualizado: {cliente.id}")
            return redirect('listar_clientes')
    else:
        form = ClienteForm(instance=cliente)
    
    return render(request, 'gestion/clientes/editar.html', {
        'form': form,
        'cliente': cliente
    })


def eliminar_cliente(request, pk):
    """Eliminar cliente"""
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        nombre = cliente.nombre
        cliente.delete()
        messages.success(request, f'Cliente {nombre} eliminado')
        logger.info(f"Cliente eliminado: {pk}")
        return redirect('listar_clientes')
    
    return render(request, 'gestion/clientes/confirmar_eliminar.html', {
        'cliente': cliente
    })


# ============================================================================
# PRODUCTOS - CRUD
# ============================================================================

def listar_productos(request):
    """Listar productos"""
    productos_list = Producto.objects.all().order_by('nombre')
    
    # Búsqueda
    buscar = request.GET.get('buscar', '')
    if buscar:
        productos_list = productos_list.filter(
            Q(nombre__icontains=buscar) |
            Q(codigo__icontains=buscar)
        )
    
    # Filtro por estado
    estado = request.GET.get('estado', '')
    if estado:
        productos_list = productos_list.filter(estado=estado)
    
    # Paginación
    paginator = Paginator(productos_list, 15)
    page = request.GET.get('page')
    try:
        productos = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        productos = paginator.page(1)
    
    logger.info(f"Listar productos - Resultados: {paginator.count}")
    
    return render(request, 'gestion/productos/listar.html', {
        'productos': productos,
        'buscar': buscar,
        'estado': estado,
    })


def crear_producto(request):
    """Crear nuevo producto"""
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            
            # Enviar evento a Kafka
            try:
                enviar_evento_kafka('productos', {
                    'tipo': 'producto_creado',
                    'producto_id': producto.id,
                    'codigo': producto.codigo,
                    'nombre': producto.nombre,
                })
            except Exception as e:
                logger.error(f"Error enviando evento a Kafka: {str(e)}")
            
            messages.success(request, f'Producto {producto.nombre} creado')
            logger.info(f"Producto creado: {producto.id}")
            return redirect('listar_productos')
    else:
        form = ProductoForm()
    
    return render(request, 'gestion/productos/crear.html', {'form': form})


def detalle_producto(request, pk):
    """Ver detalle de un producto"""
    producto = get_object_or_404(Producto, pk=pk)
    logger.info(f"Detalle producto: {producto.id}")
    return render(request, 'gestion/productos/detalle.html', {'producto': producto})


def editar_producto(request, pk):
    """Editar producto"""
    producto = get_object_or_404(Producto, pk=pk)
    
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            producto = form.save()
            messages.success(request, 'Producto actualizado')
            logger.info(f"Producto actualizado: {producto.id}")
            return redirect('listar_productos')
    else:
        form = ProductoForm(instance=producto)
    
    return render(request, 'gestion/productos/editar.html', {
        'form': form,
        'producto': producto
    })


def eliminar_producto(request, pk):
    """Eliminar producto"""
    producto = get_object_or_404(Producto, pk=pk)
    
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'Producto {nombre} eliminado')
        logger.info(f"Producto eliminado: {pk}")
        return redirect('listar_productos')
    
    return render(request, 'gestion/productos/confirmar_eliminar.html', {
        'producto': producto
    })


# ============================================================================
# ÓRDENES - CRUD
# ============================================================================

def listar_ordenes(request):
    """Listar órdenes"""
    ordenes_list = Orden.objects.all().order_by('-fecha_creacion')
    
    # Búsqueda
    buscar = request.GET.get('buscar', '')
    if buscar:
        ordenes_list = ordenes_list.filter(
            Q(numero_orden__icontains=buscar) |
            Q(cliente__nombre__icontains=buscar)
        )
    
    # Filtro por estado
    estado = request.GET.get('estado', '')
    if estado:
        ordenes_list = ordenes_list.filter(estado=estado)
    
    # Paginación
    paginator = Paginator(ordenes_list, 20)
    page = request.GET.get('page')
    try:
        ordenes = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        ordenes = paginator.page(1)
    
    logger.info(f"Listar órdenes - Resultados: {paginator.count}")
    
    return render(request, 'gestion/ordenes/listar.html', {
        'ordenes': ordenes,
        'buscar': buscar,
        'estado': estado,
    })


def crear_orden(request):
    """Crear nueva orden"""
    if request.method == 'POST':
        form = OrdenForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            # Generar número de orden único
            from datetime import datetime
            orden.numero_orden = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            orden.save()
            
            # Enviar evento a Kafka
            try:
                enviar_evento_kafka('ordenes', {
                    'tipo': 'orden_creada',
                    'orden_id': orden.id,
                    'numero_orden': orden.numero_orden,
                    'cliente_id': orden.cliente.id,
                })
            except Exception as e:
                logger.error(f"Error enviando evento a Kafka: {str(e)}")
            
            messages.success(request, f'Orden {orden.numero_orden} creada')
            logger.info(f"Orden creada: {orden.id}")
            return redirect('detalle_orden', pk=orden.pk)
    else:
        form = OrdenForm()
    
    return render(request, 'gestion/ordenes/crear.html', {'form': form})


def detalle_orden(request, pk):
    """Ver detalle de una orden"""
    orden = get_object_or_404(Orden, pk=pk)
    items = orden.items.all()
    logger.info(f"Detalle orden: {orden.id}")
    return render(request, 'gestion/ordenes/detalle.html', {
        'orden': orden,
        'items': items,
    })


def editar_orden(request, pk):
    """Editar orden"""
    orden = get_object_or_404(Orden, pk=pk)
    
    if request.method == 'POST':
        form = OrdenForm(request.POST, instance=orden)
        if form.is_valid():
            orden = form.save()
            messages.success(request, 'Orden actualizada')
            logger.info(f"Orden actualizada: {orden.id}")
            return redirect('detalle_orden', pk=orden.pk)
    else:
        form = OrdenForm(instance=orden)
    
    return render(request, 'gestion/ordenes/editar.html', {
        'form': form,
        'orden': orden
    })


def eliminar_orden(request, pk):
    """Eliminar orden"""
    orden = get_object_or_404(Orden, pk=pk)
    
    if request.method == 'POST':
        numero = orden.numero_orden
        orden.delete()
        messages.success(request, f'Orden {numero} eliminada')
        logger.info(f"Orden eliminada: {pk}")
        return redirect('listar_ordenes')
    
    return render(request, 'gestion/ordenes/confirmar_eliminar.html', {
        'orden': orden
    })


def agregar_item_orden(request, orden_pk):
    """Agregar item a una orden"""
    orden = get_object_or_404(Orden, pk=orden_pk)
    
    if request.method == 'POST':
        form = DetalleOrdenForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.orden = orden
            item.calcular_subtotal()
            item.save()
            
            # Recalcular total de la orden
            orden.calcular_total()
            orden.save()
            
            messages.success(request, 'Item agregado a la orden')
            logger.info(f"Item agregado a orden {orden.id}")
            return redirect('detalle_orden', pk=orden.pk)
    else:
        form = DetalleOrdenForm()
    
    return render(request, 'gestion/ordenes/agregar_item.html', {
        'form': form,
        'orden': orden
    })


def eliminar_item_orden(request, item_pk):
    """Eliminar item de una orden"""
    item = get_object_or_404(DetalleOrden, pk=item_pk)
    orden = item.orden
    
    if request.method == 'POST':
        item.delete()
        
        # Recalcular total de la orden
        orden.calcular_total()
        orden.save()
        
        messages.success(request, 'Item eliminado')
        logger.info(f"Item eliminado de orden {orden.id}")
        return redirect('detalle_orden', pk=orden.pk)
    
    return render(request, 'gestion/ordenes/confirmar_eliminar_item.html', {
        'item': item,
        'orden': orden
    })


# ============================================================================
# VISTAS DE ERROR
# ============================================================================

def error_400(request, exception):
    """Página de error 400"""
    return render(request, 'gestion/errores/400.html', status=400)


def error_403(request, exception):
    """Página de error 403"""
    return render(request, 'gestion/errores/403.html', status=403)


def error_404(request, exception):
    """Página de error 404"""
    return render(request, 'gestion/errores/404.html', status=404)


def error_500(request):
    """Página de error 500"""
    return render(request, 'gestion/errores/500.html', status=500)
