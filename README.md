# Sistema de Gestión Empresarial - Django REST API

**Versión:** 1.0.0  
**Fecha:** 2024  
**Estado:** Producción

## 📋 Descripción General

Sistema completo de gestión empresarial desarrollado con Django 4.2 y Django REST Framework. Incluye CRUD de clientes, productos y órdenes, API REST profesional con documentación automática (Swagger/ReDoc), integración con Kafka para mensajería de eventos, logging avanzado y seguridad HTTPS.

## 🎯 Características Principales

- ✅ **CRUD Completo** - Interfaz web para gestionar Clientes, Productos y Órdenes
- ✅ **API REST** - Endpoints profesionales con DRF y autenticación
- ✅ **Documentación API** - Swagger UI y ReDoc automáticos
- ✅ **Kafka Integration** - Productor y consumidor de eventos
- ✅ **Logging Avanzado** - Logs a consola, archivos y Kafka
- ✅ **Base de Datos SQLite** - Relaciones completas entre entidades
- ✅ **Seguridad** - CSRF, CORS, validaciones y manejo de errores
- ✅ **Interfaz Responsive** - Bootstrap 5 con diseño profesional
- ✅ **Paginación y Búsqueda** - En todos los listados
- ✅ **Migraciones Automáticas** - Versionado de BD

## 📦 Requisitos

- Python 3.10+
- pip (gestor de paquetes Python)
- Git (opcional)

## 🚀 Instalación y Setup

### 1. Clonar o Descargar el Proyecto

```bash
cd "Sistema de gsetion"
```

### 2. Crear y Activar Entorno Virtual

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

O instalar manualmente:
```bash
pip install Django==4.2.8 djangorestframework==3.14.0 django-filter==23.5 \
    django-cors-headers==4.3.1 kafka-python==2.0.2 python-dotenv==1.0.0 \
    Pillow==10.1.0 drf-spectacular==0.26.5 python-decouple==3.8 \
    requests==2.31.0 gunicorn==21.2.0
```

### 4. Configurar Variables de Entorno

Crear archivo `.env` en la raíz:

```env
DEBUG=True
SECRET_KEY=tu-clave-secreta-aqui
ALLOWED_HOSTS=localhost,127.0.0.1
KAFKA_SERVERS=localhost:9092
KAFKA_GROUP=sistema-gestion-group
```

### 5. Ejecutar Migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear Superusuario (Opcional)

```bash
python manage.py createsuperuser
```

Seguir las indicaciones para nombre de usuario, email y contraseña.

### 7. Ejecutar Servidor de Desarrollo

```bash
python manage.py runserver
```

El sistema estará disponible en: **http://localhost:8000**

## 🌐 Acceso a la Aplicación

### URLs Principales

| URL | Descripción |
|-----|-----------|
| http://localhost:8000/ | Dashboard principal |
| http://localhost:8000/clientes/ | Gestión de clientes |
| http://localhost:8000/productos/ | Gestión de productos |
| http://localhost:8000/ordenes/ | Gestión de órdenes |
| http://localhost:8000/admin/ | Panel administrativo Django |
| http://localhost:8000/api/ | API REST raíz |
| http://localhost:8000/api/docs/swagger/ | Documentación Swagger |
| http://localhost:8000/api/docs/redoc/ | Documentación ReDoc |

## 📚 Guía de Uso del CRUD

### Clientes

**Listar:** Accede a `/clientes/`
- Ver todos los clientes activos
- Búsqueda por nombre, email o cédula
- Filtrar por tipo (Individual/Empresa)
- Paginación de 10 resultados

**Crear:** Click en "Nuevo Cliente"
- Completa formulario con información
- Validación de email y cédula única
- Guarda automáticamente

**Editar:** Click en ícono lápiz
- Modifica información existente
- Valida cambios
- Guarda cambios

**Eliminar:** Click en ícono papelera
- Confirmación antes de eliminar
- Elimina cliente y relaciones

**Ver Detalle:** Click en nombre del cliente
- Información completa del cliente
- Últimas 10 órdenes asociadas
- Opciones de editar/eliminar

### Productos

**Similar al flujo de Clientes**
- `/productos/` - Listar
- `/productos/crear/` - Crear
- Campos: Código, Nombre, Descripción, Precio, Stock
- Búsqueda por nombre o código
- Filtro por estado (Disponible/Agotado)

### Órdenes

**Listar:** `/ordenes/`
- Todas las órdenes del sistema
- Búsqueda por número de orden o cliente
- Filtro por estado (Pendiente/Confirmada/Enviada/Entregada)

**Crear:** Nuevo > Seleccionar cliente > Crear
- Se genera número único automáticamente (ORD-YYYYMMDDHHMMSS)
- Especificar impuestos
- Agregar notas

**Agregar Items:** En detalle de orden
- Click "Agregar Item"
- Seleccionar producto
- Cantidad y precio unitario
- Se recalcula total automáticamente

**Editar:** Cambiar estado, impuesto, notas, fecha estimada

**Eliminar:** Confirmación requerida

## 🔌 API REST - Guía de Uso

### Autenticación

Las APIs funcionan con autenticación de sesión por defecto:

```bash
# Obtener CSRF token y login
curl -c cookies.txt http://localhost:8000/
```

### Endpoints Principales

#### Clientes

```bash
# Listar todos
GET /api/clientes/

# Filtrar por tipo
GET /api/clientes/?tipo=individual

# Búsqueda
GET /api/clientes/?search=Juan

# Crear
POST /api/clientes/
{
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "cedula_ruc": "123456789",
    "tipo": "individual",
    "direccion": "Calle 123",
    "ciudad": "Bogotá"
}

# Obtener uno
GET /api/clientes/{id}/

# Actualizar
PUT /api/clientes/{id}/

# Eliminar
DELETE /api/clientes/{id}/

# Clientes activos
GET /api/clientes/activos/
```

#### Productos

```bash
# Listar
GET /api/productos/

# Productos disponibles
GET /api/productos/disponibles/

# Bajo stock
GET /api/productos/bajo_stock/

# Crear
POST /api/productos/
{
    "codigo": "PRD-001",
    "nombre": "Laptop",
    "descripcion": "Laptop profesional",
    "precio": 1200.00,
    "stock": 5
}
```

#### Órdenes

```bash
# Listar
GET /api/ordenes/

# Detalle (con items)
GET /api/ordenes/{id}/

# Crear
POST /api/ordenes/
{
    "cliente": 1,
    "estado": "pendiente",
    "impuesto": 0.0
}

# Agregar item
POST /api/ordenes/{id}/agregar_item/
{
    "producto": 1,
    "cantidad": 2,
    "precio_unitario": 1200.00
}

# Ver items
GET /api/ordenes/{id}/items/

# Órdenes pendientes
GET /api/ordenes/pendientes/
```

#### Logs

```bash
# Listar logs
GET /api/logs/

# Solo errores
GET /api/logs/errores/

# Recientes
GET /api/logs/recientes/
```

### Ejemplos con cURL

```bash
# Listar clientes
curl -X GET http://localhost:8000/api/clientes/ \
  -H "Content-Type: application/json"

# Crear cliente
curl -X POST http://localhost:8000/api/clientes/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Empresa XYZ",
    "email": "info@xyz.com",
    "cedula_ruc": "999888777",
    "tipo": "empresa",
    "direccion": "Carrera 50 #20-30",
    "ciudad": "Medellín"
  }'
```

## 📤 Kafka Integration

### Configuración

Editar `.env`:
```env
KAFKA_SERVERS=localhost:9092
KAFKA_GROUP=sistema-gestion-grupo
```

### Topics Disponibles

- `clientes-topic` - Eventos de clientes
- `productos-topic` - Eventos de productos
- `ordenes-topic` - Eventos de órdenes
- `eventos-topic` - Eventos generales

### Ejecutar Consumidor

```bash
python manage.py consume_eventos --topics "clientes-topic,ordenes-topic"
```

### Ejemplo de Evento

Cuando se crea un cliente, se envía:
```json
{
    "tipo": "cliente_creado",
    "cliente_id": 1,
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "timestamp": "2024-01-15T10:30:00"
}
```

Los eventos se guardan en la tabla `LogEventos` de la BD.

## 📝 Logging

Los logs se guardan en la carpeta `logs/`:

- `django.log` - Logs generales de Django
- `errors.log` - Errores y excepciones
- `kafka.log` - Eventos de Kafka
- `api.log` - Requests de API

Ver logs en tiempo real:
```bash
tail -f logs/django.log
```

## 🔐 HTTPS y Seguridad

### En Desarrollo (Deshabilitado)

DEBUG=True desactiva HTTPS. Para habilitarlo:

```env
DEBUG=False
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

### Generar Certificado SSL (autofirmado)

```bash
# Generar certificado
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365

# Usar con Django en producción
# (Requiere configuración adicional con Gunicorn/Nginx)
```

### Características de Seguridad Implementadas

- ✅ CSRF Token en formularios
- ✅ CORS habilitado para desarrollo
- ✅ Validación en todos los formularios
- ✅ Sanitización de entrada
- ✅ SQL Injection preventivo (ORM)
- ✅ XSS preventivo (Templates)
- ✅ Rate limiting en API (configurable)
- ✅ Logging de actividades sensibles

## 📊 Modelos de Datos

### Cliente
- ID (PK)
- Tipo (Individual/Empresa)
- Nombre, Email, Teléfono
- Dirección, Ciudad, País
- Cédula/RUC (Única)
- Estado (Activo/Inactivo)
- Timestamps

### Producto
- ID (PK)
- Código (Único)
- Nombre, Descripción
- Precio, Stock, Stock Mínimo
- Estado, Imagen
- Timestamps

### Orden
- ID (PK)
- Número de Orden (Único, Auto-generado)
- Cliente (FK)
- Usuario (FK)
- Estado (Pendiente/Confirmada/Enviada/Entregada/Cancelada)
- Total, Impuesto
- Items (Relación 1:N)
- Notas, Timestamps

### DetalleOrden (Items)
- ID (PK)
- Orden (FK)
- Producto (FK)
- Cantidad, Precio Unitario
- Subtotal (Calculado)

### LogEventos
- ID (PK)
- Tipo, Estado
- Datos (JSON)
- Error (si aplica)
- Timestamps

### UsuarioSistema
- ID (PK)
- Nombre, Email (Único)
- Rol (Admin/Gerente/Vendedor/Cliente)
- Estado (Activo/Inactivo)
- Timestamps

## 🧪 Testing (Opcional)

Crear pruebas unitarias:

```bash
# Crear test file
python manage.py test core.tests

# Correr todos los tests
python manage.py test

# Con cobertura
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

## 📦 Estructura del Proyecto

```
Sistema de gsetion/
├── manage.py
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── db.sqlite3
├── logs/
│   ├── django.log
│   ├── errors.log
│   ├── kafka.log
│   └── api.log
├── static/
├── media/
├── templates/
│   └── gestion/
│       ├── base.html
│       ├── index.html
│       ├── clientes/
│       ├── productos/
│       ├── ordenes/
│       └── errores/
├── sistema_config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── middleware.py
├── core/
│   ├── models.py
│   ├── admin.py
│   └── migrations/
├── gestion/
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
├── api/
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── apps.py
└── eventos/
    ├── productor.py
    ├── consumidor.py
    ├── management/
    │   └── commands/
    │       └── consume_eventos.py
    └── migrations/
```

## 🚀 Despliegue en Producción

### Con Gunicorn

```bash
pip install gunicorn

# Ejecutar
gunicorn sistema_config.wsgi:application --bind 0.0.0.0:8000
```

### Con Nginx (reverse proxy)

```nginx
server {
    listen 80;
    server_name tu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /static/ {
        alias /ruta/proyecto/staticfiles/;
    }
}
```

### Checklist de Despliegue

- [ ] DEBUG = False
- [ ] SECRET_KEY cambiada y secura
- [ ] ALLOWED_HOSTS configurados
- [ ] Base de datos PostgreSQL (recomendado)
- [ ] HTTPS habilitado
- [ ] Backup automático de BD
- [ ] Logs rotados
- [ ] Monitoreo activo
- [ ] Respaldos de datos

## 🐛 Solución de Problemas

### Error: Módulo no encontrado

```bash
pip install -r requirements.txt
pip install --upgrade pip
```

### Error de Base de Datos

```bash
# Resetear BD (SOLO DESARROLLO)
python manage.py flush
python manage.py migrate
```

### Problemas con Kafka

Si Kafka no está disponible, el sistema funciona en modo simulado (logs sin envío real).

```bash
# Instalar Kafka localmente o usar Docker
docker run -d --name kafka -p 9092:9092 confluentinc/cp-kafka
```

### Limpiar Cache

```bash
python manage.py clear_cache
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete
```

## 📖 Documentación Adicional

### Django
- Docs: https://docs.djangoproject.com/4.2/
- Tutorial: https://docs.djangoproject.com/4.2/intro/

### Django REST Framework
- Docs: https://www.django-rest-framework.org/

### DRF Spectacular
- Docs: https://drf-spectacular.readthedocs.io/

### Kafka
- Docs: https://kafka.apache.org/

## 🤝 Contribuir

1. Fork el proyecto
2. Crear rama: `git checkout -b feature/MiFeature`
3. Commit: `git commit -am 'Agregar feature'`
4. Push: `git push origin feature/MiFeature`
5. Pull Request

## 📄 Licencia

MIT License - Ver LICENSE.txt

## ✉️ Soporte

Para soporte técnico: soporte@sistemagestion.local

---

**Versión:** 1.0.0  
**Última actualización:** 2024  
**Desarrollado con Django 4.2 y DRF**
