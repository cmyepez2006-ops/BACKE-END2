"""
Formularios Django para el CRUD del sistema de gestión
"""
from django import forms
from django.core.exceptions import ValidationError
from core.models import Cliente, Producto, Orden, DetalleOrden


class ClienteForm(forms.ModelForm):
    """Formulario para crear/actualizar clientes"""
    
    class Meta:
        model = Cliente
        fields = ['tipo', 'nombre', 'email', 'telefono', 'direccion', 
                  'ciudad', 'pais', 'codigo_postal', 'cedula_ruc', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre completo'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+57 300 000 0000'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Dirección completa',
                'rows': 3
            }),
            'ciudad': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ciudad'
            }),
            'pais': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'País'
            }),
            'codigo_postal': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código postal'
            }),
            'cedula_ruc': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Cédula/RUC'
            }),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        cedula = self.cleaned_data.get('cedula_ruc')
        
        # Validar que no exista otro cliente con el mismo email
        qs = Cliente.objects.filter(email=email)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('Este email ya está registrado')
        
        return email
    
    def clean_cedula_ruc(self):
        cedula = self.cleaned_data.get('cedula_ruc')
        
        # Validar que no exista otro cliente con la misma cédula
        qs = Cliente.objects.filter(cedula_ruc=cedula)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('Esta cédula/RUC ya está registrada')
        
        return cedula


class ProductoForm(forms.ModelForm):
    """Formulario para crear/actualizar productos"""
    
    class Meta:
        model = Producto
        fields = ['codigo', 'nombre', 'descripcion', 'precio', 'stock',
                  'stock_minimo', 'estado', 'imagen', 'activo']
        widgets = {
            'codigo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'PRD-001'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción del producto',
                'rows': 4
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0'
            }),
            'stock_minimo': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '5'
            }),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_codigo(self):
        codigo = self.cleaned_data.get('codigo')
        qs = Producto.objects.filter(codigo=codigo)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('Este código de producto ya existe')
        return codigo
    
    def clean_precio(self):
        precio = self.cleaned_data.get('precio')
        if precio <= 0:
            raise ValidationError('El precio debe ser mayor a 0')
        return precio


class OrdenForm(forms.ModelForm):
    """Formulario para crear/actualizar órdenes"""
    
    class Meta:
        model = Orden
        fields = ['cliente', 'estado', 'impuesto', 'notas', 'fecha_entrega_estimada']
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'impuesto': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'notas': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Notas adicionales',
                'rows': 3
            }),
            'fecha_entrega_estimada': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }


class DetalleOrdenForm(forms.ModelForm):
    """Formulario para agregar items a una orden"""
    
    class Meta:
        model = DetalleOrden
        fields = ['producto', 'cantidad', 'precio_unitario']
        widgets = {
            'producto': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '1'
            }),
            'precio_unitario': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
        }
    
    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')
        if cantidad <= 0:
            raise ValidationError('La cantidad debe ser mayor a 0')
        return cantidad


class BusquedaForm(forms.Form):
    """Formulario para búsqueda general"""
    
    TIPOS_BUSQUEDA = (
        ('clientes', 'Clientes'),
        ('productos', 'Productos'),
        ('ordenes', 'Órdenes'),
    )
    
    tipo = forms.ChoiceField(
        choices=TIPOS_BUSQUEDA,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    termino = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar...'
        })
    )
