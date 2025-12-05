# Manual de Usuario - Sistema de Gestión Empresarial

**Versión:** 1.0.0  
**Última actualización:** Diciembre 2024

---

## 📑 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Primeros Pasos](#primeros-pasos)
3. [Gestión de Clientes](#gestión-de-clientes)
4. [Gestión de Productos](#gestión-de-productos)
5. [Gestión de Órdenes](#gestión-de-órdenes)
6. [API REST](#api-rest)
7. [Kafka y Eventos](#kafka-y-eventos)
8. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## 🎯 Introducción

El **Sistema de Gestión Empresarial** es una plataforma completa para administrar:
- **Clientes** - Información de contactos y empresas
- **Productos** - Catálogo de artículos disponibles
- **Órdenes** - Órdenes de compra y venta

El sistema funciona tanto en **interfaz web** como mediante **API REST**.

### Características Principales

✅ Interfaz intuitiva y responsiva  
✅ Búsqueda y filtrado avanzado  
✅ Exportación de datos (JSON vía API)  
✅ Logging completo de operaciones  
✅ Integración con Kafka para eventos  
✅ Documentación automática de API  

---

## 🚀 Primeros Pasos

### Acceder al Sistema

1. Abre tu navegador
2. Ve a: **http://localhost:8000**
3. Verás el Dashboard principal

### Estructura de la Interfaz

```
┌─────────────────────────────────────────────────┐
│  NAVBAR (Navegación Principal)                  │
├──────────────┬──────────────────────────────────┤
│  SIDEBAR     │  CONTENIDO PRINCIPAL             │
│  (Menú)      │  (Vistas, Formularios, Tablas)  │
│              │                                  │
│ • Dashboard  │                                  │
│ • Clientes   │                                  │
│ • Productos  │                                  │
│ • Órdenes    │                                  │
└──────────────┴──────────────────────────────────┘
```

### Navegación Rápida

| Elemento | Ubicación | Acceso |
|----------|-----------|--------|
| Dashboard | Inicio | Click logo o "Inicio" |
| Clientes | Sidebar | Click "Clientes" |
| Productos | Sidebar | Click "Productos" |
| Órdenes | Sidebar | Click "Órdenes" |
| Admin | Navbar | Click "Admin" → "Panel Admin" |
| API Docs | Navbar | Click "Admin" → "API Docs" |

---

## 👥 Gestión de Clientes

### Ver Listado de Clientes

**Paso 1:** En el sidebar, haz click en **"Clientes"**

Verás una tabla con:
- Nombre del cliente
- Email
- Tipo (Persona Individual o Empresa)
- Teléfono
- Cédula/RUC
- Estado (Activo/Inactivo)
- Botones de acción

### Buscar Clientes

En el formulario de búsqueda arriba de la tabla:

1. **Por nombre:** Escribe el nombre completo o parcial
2. **Por email:** Escribe el correo electrónico
3. **Por documento:** Escribe la cédula o RUC
4. Haz click **"Buscar"**

### Filtrar por Tipo

1. En el selector "Tipo", elige:
   - "Todos los tipos"
   - "Persona Individual"
   - "Empresa"
2. Haz click **"Buscar"**

### Crear Nuevo Cliente

**Paso 1:** Click en botón **"+ Nuevo Cliente"** (arriba a la derecha)

**Paso 2:** Completa el formulario:

| Campo | Descripción | Requerido |
|-------|-----------|-----------|
| Tipo | Individual o Empresa | ✓ |
| Nombre | Nombre completo | ✓ |
| Email | Correo único | ✓ |
| Teléfono | Número de contacto | ✗ |
| Dirección | Dirección completa | ✓ |
| Ciudad | Ciudad de residencia | ✓ |
| País | País | ✓ |
| Código Postal | Código postal | ✗ |
| Cédula/RUC | Documento único | ✓ |
| Activo | Marcar para activar | ✗ |

**Paso 3:** Haz click **"Crear Cliente"**

**Resultado:** Se muestra un mensaje de éxito y se redirige al listado

### Ver Detalle de Cliente

1. En el listado, haz click en el **nombre del cliente**
2. Se abre página con:
   - Información completa del cliente
   - Últimas órdenes asociadas
   - Botones de editar/eliminar

### Editar Cliente

**Opción 1 - Desde listado:**
1. Haz click en el ícono **lápiz** (✎)

**Opción 2 - Desde detalle:**
1. Haz click en botón **"Editar"**

**Paso 2:** Modifica los campos que necesites

**Paso 3:** Haz click **"Guardar Cambios"**

### Eliminar Cliente

**Paso 1:** En el listado, haz click en el ícono **papelera** (🗑)

O en detalle del cliente:
1. Haz click en botón **"Eliminar"**

**Paso 2:** Se abre un diálogo de confirmación

**Paso 3:** Haz click **"Sí, Eliminar"**

⚠️ **ADVERTENCIA:** Esta acción no se puede deshacer

### Paginación

Si hay muchos clientes:
- Navega entre páginas con los botones de paginación abajo
- Cada página muestra 10 clientes
- Indicador muestra: "Página X de Y"

---

## 📦 Gestión de Productos

### Ver Listado de Productos

Click en sidebar → **"Productos"**

Verás tabla con:
- Código del producto
- Nombre
- Precio (en dólares)
- Stock disponible
- Estado (Disponible/Agotado)
- Botones de acción

### Buscar Productos

En el formulario de búsqueda:
1. **Por nombre:** Escribe nombre del producto
2. **Por código:** Escribe el código SKU
3. Haz click **"Buscar"**

### Filtrar por Estado

Selector "Estado":
- "Todos los estados"
- "Disponible"
- "Agotado"
- "Discontinuado"

Luego click **"Buscar"**

### Crear Producto

**Paso 1:** Click en **"+ Nuevo Producto"**

**Paso 2:** Completa el formulario:

| Campo | Descripción | Ejemplo |
|-------|-----------|---------|
| Código | Código único (SKU) | PRD-001 |
| Nombre | Nombre del producto | Laptop Dell |
| Descripción | Descripción detallada | Laptop profesional 15" |
| Precio | Precio unitario | 1200.00 |
| Stock | Cantidad disponible | 50 |
| Stock Mínimo | Mínimo para alertas | 10 |
| Estado | Disponible/Agotado/Discontinuado | Disponible |
| Imagen | Archivo de imagen (opcional) | - |

**Paso 3:** Click **"Crear Producto"**

### Editar Producto

1. En listado: Click en ícono **lápiz**
2. O en detalle: Click en **"Editar"**
3. Modifica campos
4. Click **"Guardar Cambios"**

### Eliminar Producto

1. En listado: Click en ícono **papelera**
2. Confirma eliminación

### Información Producto

Haz click en:
- **Nombre** - Abre página detallada
- **Precio** - Acceso directo a editar
- **Código** - Acceso directo a editar

---

## 📋 Gestión de Órdenes

### Ver Órdenes

Click en sidebar → **"Órdenes"**

Tabla muestra:
- Número de orden (ORD-...)
- Nombre del cliente
- Estado
- Total de la orden
- Fecha de creación
- Botones de acción

### Buscar Órdenes

**Por número de orden:**
1. Escribe el número (ej: ORD-20240115...)
2. Click **"Buscar"**

**Por nombre de cliente:**
1. Escribe nombre del cliente
2. Click **"Buscar"**

### Filtrar por Estado

Estados disponibles:
- Pendiente (sin procesar)
- Confirmada (cliente aceptó)
- Enviada (en tránsito)
- Entregada (completada)
- Cancelada (anulada)

**Para filtrar:**
1. Selecciona estado en combo
2. Click **"Buscar"**

### Crear Orden

**Paso 1:** Click en **"+ Nueva Orden"**

**Paso 2:** Selecciona cliente en dropdown

**Paso 3:** Completa datos:
- **Estado:** Selecciona estado inicial (Pendiente)
- **Impuesto:** Escribe monto (ej: 50.00)
- **Fecha entrega estimada:** Selecciona fecha si aplica
- **Notas:** Escribe notas adicionales

**Paso 4:** Click **"Crear Orden"**

**Resultado:** 
- Se genera número único automáticamente
- Se redirige a detalle de la orden

### Agregar Items a Orden

En la página de **detalle de la orden**:

**Paso 1:** Click en botón **"+ Agregar Item"**

**Paso 2:** Completa formulario:
- **Producto:** Selecciona de dropdown
- **Cantidad:** Escribe cantidad (mín. 1)
- **Precio unitario:** Escribe precio (se autocompleta)

**Paso 3:** Click **"Agregar Item"**

**Resultado:**
- Item aparece en tabla
- Total de orden se actualiza automáticamente

### Ver Detalle de Orden

Haz click en **número de orden** desde listado

Se abre página con:
- Información general de la orden
- Totales (subtotal + impuesto)
- Tabla de items agregados
- Botones para: editar, agregar items, eliminar

### Editar Orden

**Paso 1:** En detalle, click **"Editar"**

**Paso 2:** Modifica:
- Estado (cambiar estado del pedido)
- Impuesto (ajustar monto de impuesto)
- Notas
- Fecha estimada de entrega

**Paso 3:** Click **"Guardar Cambios"**

### Eliminar Item de Orden

En tabla de items:
1. Click en ícono **papelera** del item
2. Confirma eliminación
3. Total se recalcula automáticamente

### Eliminar Orden Completa

**Paso 1:** En detalle o listado, click ícono papelera

**Paso 2:** Confirma en diálogo

⚠️ Esto elimina la orden Y todos sus items

### Estados de Orden

```
Pendiente → Confirmada → Enviada → Entregada
    ↓                                    ↓
    └─────────────→ Cancelada ←─────────┘
```

- **Pendiente:** Orden creada, sin confirmar
- **Confirmada:** Cliente aceptó la orden
- **Enviada:** Orden en tránsito
- **Entregada:** Cliente recibió
- **Cancelada:** Orden anulada

---

## 🔌 API REST

### Acceder a Documentación

**Swagger (Recomendado):**
1. Click en Navbar → "Admin" → "API Docs"
2. O ve directamente a: http://localhost:8000/api/docs/swagger/

**ReDoc (Alternativa):**
http://localhost:8000/api/docs/redoc/

### Estructura de Request

```
GET /api/clientes/
Headers:
  Content-Type: application/json
  Authorization: Session-Token

Parámetros:
  ?search=Juan
  ?tipo=individual
  ?page=1
```

### Ejemplos de Uso

#### Listar Clientes

```bash
curl http://localhost:8000/api/clientes/ \
  -H "Content-Type: application/json"

# Con filtros
curl "http://localhost:8000/api/clientes/?tipo=empresa" \
  -H "Content-Type: application/json"
```

**Respuesta:**
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/clientes/?page=2",
  "results": [
    {
      "id": 1,
      "nombre": "Juan Pérez",
      "email": "juan@example.com",
      "tipo": "individual",
      "activo": true
    }
  ]
}
```

#### Crear Cliente

```bash
curl -X POST http://localhost:8000/api/clientes/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Empresa ABC",
    "email": "info@abc.com",
    "cedula_ruc": "900123456",
    "tipo": "empresa",
    "direccion": "Calle 50",
    "ciudad": "Bogotá"
  }'
```

#### Obtener Cliente Específico

```bash
curl http://localhost:8000/api/clientes/1/
```

#### Actualizar Cliente

```bash
curl -X PUT http://localhost:8000/api/clientes/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Nuevo Nombre",
    "activo": false
  }'
```

#### Eliminar Cliente

```bash
curl -X DELETE http://localhost:8000/api/clientes/1/
```

### Filtros y Búsqueda Disponibles

**Clientes:**
- `?search=nombre` - Buscar por nombre, email
- `?tipo=individual` - Filtrar por tipo
- `?activo=true` - Filtrar activos

**Productos:**
- `?search=laptop` - Buscar por nombre/código
- `?estado=disponible` - Filtrar por estado
- `?ordering=-precio` - Ordenar

**Órdenes:**
- `?search=ORD` - Buscar por número
- `?estado=pendiente` - Filtrar por estado
- `?cliente=1` - Filtrar por cliente

### Códigos de Respuesta HTTP

| Código | Significado | Ejemplo |
|--------|-----------|---------|
| 200 | OK - Solicitud exitosa | GET correcto |
| 201 | Creado - Recurso creado | POST correcto |
| 204 | Sin contenido - Eliminado | DELETE correcto |
| 400 | Error de solicitud | Datos inválidos |
| 404 | No encontrado | Recurso no existe |
| 500 | Error del servidor | Error del sistema |

---

## 📤 Kafka y Eventos

### Configuración de Kafka

El sistema envía automáticamente eventos a Kafka cuando:

**Eventos Producidos:**
- ✓ Se crea un cliente → `cliente_creado`
- ✓ Se actualiza un cliente → `cliente_actualizado`
- ✓ Se crea un producto → `producto_creado`
- ✓ Se actualiza un producto → `producto_actualizado`
- ✓ Se crea una orden → `orden_creada`
- ✓ Se actualiza una orden → `orden_actualizada`

### Ejecutar Consumidor Kafka

```bash
# Terminal 1: Servidor Django
python manage.py runserver

# Terminal 2: Consumidor de eventos
python manage.py consume_eventos
```

### Ver Eventos en BD

Los eventos se guardan en tabla **LogEventos**:

1. Ve a: http://localhost:8000/admin/
2. Login con credenciales de admin
3. Entra a "LogEventos"
4. Verás lista de eventos procesados

### Estructura de Evento

Cuando se crea un cliente, se genera:

```json
{
  "tipo": "cliente_creado",
  "cliente_id": 1,
  "nombre": "Juan Pérez",
  "email": "juan@example.com",
  "cedula_ruc": "123456789",
  "timestamp": "2024-01-15T10:30:00"
}
```

### API de Logs

Acceder a eventos vía API:

```bash
# Listar todos los logs
GET /api/logs/

# Listar solo errores
GET /api/logs/errores/

# Últimos 100 eventos
GET /api/logs/recientes/

# Filtrar por tipo
GET /api/logs/?tipo=cliente_creado
```

---

## ❓ Preguntas Frecuentes

### ¿Cómo cambio mi contraseña?

1. Ve a http://localhost:8000/admin/
2. Click en tu usuario arriba a la derecha
3. Click "Cambiar contraseña"
4. Ingresa contraseña actual y nueva

### ¿Puedo exportar datos?

**Opción 1 - Desde API:**
```bash
curl http://localhost:8000/api/clientes/ > clientes.json
```

**Opción 2 - Desde Admin:**
1. Ve a Django Admin
2. Selecciona registros
3. Acción: "Exportar seleccionados como CSV"

### ¿Qué pasa si olvido un producto en una orden?

Puedes:
1. Entrar a detalle de la orden
2. Click "Agregar Item"
3. Añadir el producto faltante

### ¿Cómo borro todo y empiezo de cero?

⚠️ **SOLO PARA DESARROLLO:**

```bash
python manage.py flush  # Borra toda la BD
python manage.py migrate  # Recrea estructuras
python manage.py createsuperuser  # Crea nuevo admin
```

### ¿El sistema tiene respaldo automático?

No en desarrollo. Para producción:
- SQLite: Hacer backup de `db.sqlite3`
- PostgreSQL: Usar `pg_dump`

### ¿Qué significan los badges de color?

- 🔵 **Azul:** Información (tipo, categoría)
- 🟢 **Verde:** Activo, disponible
- 🟡 **Amarillo:** En proceso, pendiente
- 🔴 **Rojo:** Error, inactivo, cancelado

### ¿Puedo usar desde teléfono?

¡Sí! La interfaz es responsiva y funciona en:
- 📱 Smartphones
- 📱 Tablets
- 💻 Desktops

### ¿Qué pasa si se cae el servidor?

Los datos se guardan automáticamente en `db.sqlite3`. Simplemente reinicia:

```bash
python manage.py runserver
```

### ¿Cómo veo los logs de errores?

Ver en terminal donde corre Django, o en archivo:
```bash
tail -f logs/errors.log
```

### ¿Puedo personalizar el logo/colores?

Sí, en `templates/gestion/base.html` y `static/` (crear con CSS custom)

### ¿Necesito internet para usar?

No, es un sistema completamente local. Solo necesitas:
- Python instalado
- Las dependencias (pip install -r requirements.txt)
- Servidor Django corriendo

---

## 📞 Soporte

Para problemas técnicos:
1. Consulta el archivo `README.md` (sección Troubleshooting)
2. Revisa los logs en carpeta `logs/`
3. Contacta: soporte@sistemagestion.local

---

**Manual de Usuario - Sistema de Gestión Empresarial v1.0**  
Última actualización: Diciembre 2024
