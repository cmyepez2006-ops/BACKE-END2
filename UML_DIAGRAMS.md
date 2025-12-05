# 📊 Diagramas UML - Sistema de Gestión Empresarial

**Documentación de Diagramas UML**  
**Versión:** 1.0.0

---

## 📑 Tabla de Contenidos

1. [Diagrama de Clases](#diagrama-de-clases)
2. [Diagrama de Casos de Uso](#diagrama-de-casos-de-uso)
3. [Diagrama de Actividad](#diagrama-de-actividad)
4. [Diagrama de Secuencia](#diagrama-de-secuencia)
5. [Diagrama de Estados](#diagrama-de-estados)
6. [Diagrama de Componentes](#diagrama-de-componentes)
7. [Diagrama de Despliegue](#diagrama-de-despliegue)
8. [Diagrama de Comunicación](#diagrama-de-comunicación)
9. [Diagrama de Paquetes](#diagrama-de-paquetes)

---

## 1. Diagrama de Clases

**Descripción:** Muestra todas las entidades del sistema y sus relaciones

```
┌────────────────────────────────────────────────────────────────────┐
│                      MODELO DE DATOS                              │
└────────────────────────────────────────────────────────────────────┘

         ┌──────────────────────────┐
         │  UsuarioSistema          │
         ├──────────────────────────┤
         │ - id: int (PK)          │
         │ - usuario: str (UNIQUE) │
         │ - email: str (UNIQUE)   │
         │ - rol: str (enum)       │
         │ - activo: bool          │
         │ - fecha_creacion: date  │
         └────────┬─────────────────┘
                  │
                  │ 1
                  │ (Crea)
                  │
                  ▼
         ┌──────────────────────────┐
         │  Cliente                 │
         ├──────────────────────────┤
         │ - id: int (PK)          │
         │ - nombre: str           │
         │ - email: str (UNIQUE)   │
         │ - cedula_ruc: str       │
         │ - tipo: str (enum)      │
         │ - direccion: str        │
         │ - ciudad: str           │
         │ - pais: str             │
         │ - telefono: str         │
         │ - activo: bool          │
         │ - fecha_creacion: date  │
         │ - usuario_creacion: FK→ │
         └────────┬─────────────────┘
                  │
                  │ 1:N
                  │ (Realiza)
                  │
                  ▼
         ┌──────────────────────────┐
         │  Orden                   │
         ├──────────────────────────┤
         │ - id: int (PK)          │
         │ - numero_orden: str     │
         │ - cliente: FK→Cliente   │
         │ - usuario: FK→Usuario   │
         │ - estado: str (enum)    │
         │ - fecha_orden: date     │
         │ - subtotal: decimal     │
         │ - impuesto: decimal     │
         │ - total: decimal        │
         │ - notas: text           │
         │ - fecha_entrega: date   │
         └────────┬─────────────────┘
                  │
                  │ 1:N
                  │ (Contiene)
                  │
                  ▼
         ┌──────────────────────────┐
         │  DetalleOrden            │
         ├──────────────────────────┤
         │ - id: int (PK)          │
         │ - orden: FK→Orden       │
         │ - producto: FK→Producto │
         │ - cantidad: int         │
         │ - precio_unitario: dec  │
         │ - subtotal: decimal     │
         │ - fecha_agregado: date  │
         └────────────────────────┘
                  │
                  │ N:1
                  │ (Es parte de)
                  │
         ┌────────┴─────────────────┐
         │                          │
         │                          ▼
         │              ┌──────────────────────────┐
         │              │  Producto                │
         │              ├──────────────────────────┤
         │              │ - id: int (PK)          │
         │              │ - codigo: str (UNIQUE)  │
         │              │ - nombre: str           │
         │              │ - descripcion: text     │
         │              │ - precio: decimal       │
         │              │ - stock: int            │
         │              │ - stock_minimo: int     │
         │              │ - estado: str (enum)    │
         │              │ - archivo: FileField    │
         │              │ - usuario_creacion: FK→ │
         │              │ - fecha_creacion: date  │
         │              └──────────────────────────┘
         │
         └──────────────────────────┐
                                    │
                                    ▼
         ┌──────────────────────────┐
         │  LogEventos              │
         ├──────────────────────────┤
         │ - id: int (PK)          │
         │ - tipo_evento: str      │
         │ - entidad: str          │
         │ - entidad_id: int       │
         │ - usuario: FK→Usuario   │
         │ - datos_json: JSONField │
         │ - fecha_evento: date    │
         │ - ip_origen: str        │
         │ - navegador: str        │
         └──────────────────────────┘
```

**Relaciones:**
- Usuario (1) ──> (N) Cliente
- Usuario (1) ──> (N) Orden
- Cliente (1) ──> (N) Orden
- Orden (1) ──> (N) DetalleOrden
- Producto (1) ──> (N) DetalleOrden

**Índices Creados:**
- `idx_cliente_email` - Email único
- `idx_cliente_cedula_ruc` - Documento único
- `idx_producto_codigo` - Código único
- `idx_orden_numero` - Número único
- `idx_detalle_producto` - Búsqueda rápida
- `idx_usuario_email` - Email único

---

## 2. Diagrama de Casos de Uso

**Descripción:** Interacciones entre usuarios y sistema

```
                        ┌────────────────────────┐
                        │   Sistema de Gestión   │
                        └────────────────────────┘
                                    │
                ┌───────────────────┼────────────────────┐
                │                   │                    │
                ▼                   ▼                    ▼

        ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
        │ GESTIÓN DE   │    │ GESTIÓN DE   │    │ GESTIÓN DE   │
        │ CLIENTES     │    │ PRODUCTOS    │    │ ÓRDENES      │
        └───────┬──────┘    └───────┬──────┘    └───────┬──────┘
                │                   │                    │
        ┌───────┼───────────┐       │          ┌────────┼─────────┐
        │       │           │       │          │        │         │
        ▼       ▼           ▼       ▼          ▼        ▼         ▼

    ┌─────┐ ┌──────┐ ┌──────┐ ┌─────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌─────┐
    │Ver  │ │Crear │ │Editar│ │Ver  │ │Crear │ │Ver   │ │Crear │ │Ver  │
    │lista│ │nuevo │ │datos │ │lista│ │nuevo │ │lista │ │nueva │ │API  │
    │     │ │      │ │      │ │     │ │      │ │      │ │      │ │Docs │
    └─────┘ └──────┘ └──────┘ └─────┘ └──────┘ └──────┘ └──────┘ └─────┘
        │       │       │       │       │       │       │       │
        │       ▼       ▼       │       ▼       │       ▼       │
        │    ┌─────────────┐    │    ┌─────────┐       │       │
        └────┤ ACCIONES    │────┴────┤ BUSCAR/ │       │       │
             │ COMUNES     │         │ FILTRAR │       │       │
             └─────────────┘         └─────────┘       │       │
                 │                                      │       │
         ┌───────┼──────────┬────────────────────────────┘       │
         │       │          │                                    │
         ▼       ▼          ▼                                    ▼

    ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────┐
    │ Generar evento Kafka │  │ Registrar LogEventos │  │ Consultar API│
    └──────────────────────┘  └──────────────────────┘  └──────────────┘
```

**Actores:**
1. **Usuario** - Interactúa con CRUD
2. **Sistema** - Procesa eventos automáticamente
3. **Kafka** - Recibe eventos
4. **API** - Proporciona datos en JSON

**Casos de Uso Principales:**

| Caso de Uso | Actor | Descripción |
|-------------|-------|-------------|
| Listar clientes | Usuario | Ver tabla con búsqueda/filtro |
| Crear cliente | Usuario | Llenar formulario y guardar |
| Editar cliente | Usuario | Modificar datos existentes |
| Eliminar cliente | Usuario | Borrar registro con confirmación |
| Ver detalle | Usuario | Abrir página con información |
| Consultar API | Sistema | GET /api/recurso/ |
| Crear vía API | Sistema | POST /api/recurso/ |
| Registrar evento | Sistema | Guardar en LogEventos |
| Enviar a Kafka | Sistema | Produce event message |

---

## 3. Diagrama de Actividad

**Descripción:** Flujo de ejecución cuando se crea un cliente

```
                            INICIO
                              │
                              ▼
                   ┌──────────────────────┐
                   │ Usuario accede a:    │
                   │ "Nuevo Cliente"      │
                   └──────────┬───────────┘
                              │
                              ▼
                   ┌──────────────────────┐
                   │ Carga formulario     │
                   │ ClienteForm()        │
                   └──────────┬───────────┘
                              │
                              ▼
                   ┌──────────────────────┐
                   │ Usuario completa     │
                   │ campos del formulario │
                   └──────────┬───────────┘
                              │
                              ▼
                   ┌──────────────────────┐
                   │ Hace submit de form  │
                   │ POST request         │
                   └──────────┬───────────┘
                              │
                              ▼
                   ┌──────────────────────┐
                   │ Valida datos en      │
                   │ ClienteForm.is_valid │
                   └──────────┬───────────┘
                              │
                 ┌────────────┴────────────┐
                 │ válido?                 │ inválido?
                 ▼                         ▼
        ┌──────────────────┐    ┌──────────────────┐
        │ Crea instancia   │    │ Muestra errores  │
        │ Cliente en BD    │    │ en formulario    │
        │ cliente.save()   │    └───────────┬──────┘
        └──────────┬───────┘               │
                   │◄──────────────────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Obtiene usuario      │
        │ request.user         │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Llama a función      │
        │ enviar_evento_kafka()│
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Productor Kafka      │
        │ envía JSON:          │
        │ {                    │
        │  "tipo":"cliente.."  │
        │  "cliente_id": id    │
        │  "timestamp": now    │
        │ }                    │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Consumidor Kafka     │
        │ recibe evento        │
        │ consume_eventos.py   │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Parsea JSON          │
        │ ValidaValida evento  │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Guarda en LogEventos │
        │ LogEventos.objects   │
        │ .create()            │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Redirige a listado   │
        │ clientes (redirect)  │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Muestra mensaje de   │
        │ éxito en pantalla    │
        │ "Cliente creado"     │
        └──────────┬───────────┘
                   │
                   ▼
                  FIN
```

**Estados Principales:**
1. **Entrada:** Cliente accede a formulario
2. **Procesamiento:** Validación y almacenamiento
3. **Integración:** Envío de evento a Kafka
4. **Persistencia:** Consumidor guarda en BD
5. **Salida:** Confirmación en pantalla

---

## 4. Diagrama de Secuencia

**Descripción:** Interacción entre componentes en tiempo real

```
ACTOR          VIEW              FORM             MODELO          KAFKA
 │              │                 │                 │              │
 │─ GET /      ─>│                 │                 │              │
 │  clientes/   │                 │                 │              │
 │              │                 │                 │              │
 │<─ HTML ──────│                 │                 │              │
 │  (listado)   │                 │                 │              │
 │              │                 │                 │              │
 │─ POST /     ─>│                 │                 │              │
 │  clientes/  │                 │                 │              │
 │  crear/     │                 │                 │              │
 │              │                 │                 │              │
 │              │ form.is_valid()│                 │              │
 │              │────────────────>│                 │              │
 │              │<─────────────────│                 │              │
 │              │   True/False   │                 │              │
 │              │                 │                 │              │
 │              │ IF válido:      │                 │              │
 │              │   cliente=form. │                 │              │
 │              │   save()────────────────────────>│              │
 │              │                 │                 │              │
 │              │                 │             INSERT ID         │
 │              │                 │              cliente          │
 │              │<────────────────────────────────│              │
 │              │      cliente.id │                 │              │
 │              │                 │                 │              │
 │              │ enviar_evento_kafka(cliente_id)  │              │
 │              │─────────────────────────────────────────────────>│
 │              │                 │                 │              │
 │              │                 │                 │         Produce
 │              │                 │                 │         Event
 │              │                 │                 │              │
 │              │                 │                 │<─ ACK ───────│
 │              │<─────────────────────────────────────────────────│
 │              │                 │                 │              │
 │<─ Redirect ──│                 │                 │              │
 │  /clientes   │                 │                 │              │
 │ (msg: éxito) │                 │                 │              │
 │              │                 │              Consumidor        │
 │              │                 │              consume...        │
 │              │                 │                 │<─ pull ──────│
 │              │                 │                 │   event      │
 │              │                 │              LogEventos        │
 │              │                 │              .create()        │
```

**Flujo de Mensajes:**
1. Actor envía GET (request)
2. View renderiza template HTML
3. Actor submits POST (formulario)
4. Form valida datos
5. Modelo inserta en BD
6. View envía evento a Kafka
7. Consumidor recibe del topic
8. Consumidor guarda en LogEventos
9. View redirige a listado con mensaje

---

## 5. Diagrama de Estados

**Descripción:** Estados posibles de una Orden

```
                        ┌─────────────────────┐
                        │   CREAR ORDEN       │
                        └──────────┬──────────┘
                                   │
                                   ▼
                        ┌─────────────────────┐
                  ┌─────│   PENDIENTE ✓       │◄─────┐
                  │     │ (Sin confirmar)     │      │
                  │     └─────┬───────────────┘      │
                  │           │                      │
                  │ Error /    │ Confirmar        Reintentar
                  │ Cancelar   │ cambio de        cambio de
                  │            │ producto         estado
                  │            ▼                      │
                  │     ┌─────────────────────┐       │
                  │     │ CONFIRMADA ✓✓       │◄──────┘
                  │     │ (Cliente aceptó)    │
                  │     └─────┬───────────────┘
                  │           │
                  │           │ Enviada
                  │           │ (cambiar estado)
                  │           ▼
                  │     ┌─────────────────────┐
                  │     │ ENVIADA ✓✓✓         │
                  │     │ (En tránsito)       │
                  │     └─────┬───────────────┘
                  │           │
                  │           │ Entregada
                  │           │ (cambiar estado)
                  │           ▼
                  │     ┌─────────────────────┐
                  │     │ ENTREGADA ✓✓✓✓      │
                  │     │ (Completada)        │
                  │     └─────┬───────────────┘
                  │           │
                  │           │ FIN
                  │           ▼
                  │     ┌──────────────────────┐
                  └────>│ CANCELADA ✗          │
                        │ (Anulada)            │
                        └──────────────────────┘


EVENTOS QUE CAMBIAN ESTADO:
┌──────────────────────────────────────────────────┐
│ PENDIENTE                                        │
├──────────────────────────────────────────────────┤
│ • orden_creada                                   │
│ • set_estado('confirmada')                       │
└──────────────────────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────┐
│ CONFIRMADA                                       │
├──────────────────────────────────────────────────┤
│ • orden_actualizada (estado)                     │
│ • set_estado('enviada')                          │
└──────────────────────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────┐
│ ENVIADA                                          │
├──────────────────────────────────────────────────┤
│ • orden_actualizada (estado)                     │
│ • set_estado('entregada')                        │
└──────────────────────────────────────────────────┘
                      │
                      ▼
┌──────────────────────────────────────────────────┐
│ ENTREGADA                                        │
├──────────────────────────────────────────────────┤
│ • orden_actualizada (estado)                     │
│ • FIN DEL CICLO                                  │
└──────────────────────────────────────────────────┘

CANCELACIÓN (en cualquier momento):
┌──────────────────────────────────────────────────┐
│ * CANCELADA                                      │
├──────────────────────────────────────────────────┤
│ • orden_cancelada                                │
│ • evento enviado a Kafka                         │
│ • LogEventos registrado                          │
└──────────────────────────────────────────────────┘
```

---

## 6. Diagrama de Componentes

**Descripción:** Arquitectura de módulos del sistema

```
┌──────────────────────────────────────────────────────────────┐
│            SISTEMA DE GESTIÓN EMPRESARIAL                   │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│   ┌─────────────────────┐   ┌─────────────────────┐        │
│   │   APLICACIÓN CORE   │   │  APLICACIÓN GESTION │        │
│   ├─────────────────────┤   ├─────────────────────┤        │
│   │ • models.py         │───│ • views.py          │        │
│   │ • admin.py          │   │ • forms.py          │        │
│   │ • apps.py           │   │ • urls.py           │        │
│   │                     │   │ • templates/        │        │
│   └────────┬────────────┘   └────────┬────────────┘        │
│            │                         │                      │
│            └────────────┬────────────┘                      │
│                         │                                   │
│                         ▼                                   │
│   ┌─────────────────────────────────────────┐             │
│   │    APLICACIÓN API REST (DRF)            │             │
│   ├─────────────────────────────────────────┤             │
│   │ • serializers.py                        │             │
│   │ • views.py (ViewSets)                   │             │
│   │ • urls.py (Router)                      │             │
│   │ • permissions.py                        │             │
│   └────────┬────────────────────────────────┘             │
│            │                                               │
│            ▼                                               │
│   ┌─────────────────────────────────────────┐             │
│   │   APLICACIÓN EVENTOS (KAFKA)            │             │
│   ├─────────────────────────────────────────┤             │
│   │ • productor.py                          │             │
│   │ • consumidor.py                         │             │
│   │ • management/commands/                  │             │
│   │   consume_eventos.py                    │             │
│   └────────┬────────────────────────────────┘             │
│            │                                               │
│            ▼                                               │
│   ┌─────────────────────────────────────────┐             │
│   │   SERVICIOS COMPARTIDOS                 │             │
│   ├─────────────────────────────────────────┤             │
│   │ • middleware.py                         │             │
│   │ • logging.py                            │             │
│   │ • settings.py                           │             │
│   │ • urls.py (configuración)               │             │
│   └────────┬────────────────────────────────┘             │
│            │                                               │
└────────────┼───────────────────────────────────────────────┘
             │
             │ depende de
             ▼
┌──────────────────────────────────────────────────────────────┐
│            DEPENDENCIAS EXTERNAS                             │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Django     │  │   DRF        │  │   Kafka      │      │
│  │   4.2.8      │  │   3.14.0     │  │   2.0.2      │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  DRF-Spec.   │  │   CORS       │  │ Decouple     │      │
│  │   0.26.5     │  │   Headers    │  │   0.21.1     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

**Componentes:**
- **core:** Modelos principales (UsuarioSistema, Cliente, Producto)
- **gestion:** Vistas y formularios para CRUD
- **api:** REST API con DRF
- **eventos:** Integración Kafka
- **middleware:** Procesamiento global de requests

---

## 7. Diagrama de Despliegue

**Descripción:** Arquitectura de infraestructura en producción

```
┌──────────────────────────────────────────────────────┐
│              INTERNET / LAN                          │
└────────────────────┬─────────────────────────────────┘
                     │ HTTPS
                     ▼
┌──────────────────────────────────────────────────────┐
│         LOAD BALANCER / PROXY REVERSO                │
│         (nginx - puerto 443/80)                      │
└────────────────────┬─────────────────────────────────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
         ▼           ▼           ▼
    ┌─────────┐ ┌─────────┐ ┌─────────┐
    │ Gunicorn│ │Gunicorn │ │Gunicorn │
    │  :8000  │ │ :8001   │ │ :8002   │
    └────┬────┘ └────┬────┘ └────┬────┘
         │           │           │
         └───────────┼───────────┘
                     │
                     ▼
    ┌──────────────────────────────┐
    │  APLICACIÓN DJANGO            │
    │  Archivos estáticos + media   │
    └──────────────────────────────┘
                     │
                     ▼
    ┌──────────────────────────────┐
    │  BASE DE DATOS                │
    │  PostgreSQL (producción)      │
    │  ├─ usuarios                  │
    │  ├─ clientes                  │
    │  ├─ productos                 │
    │  ├─ órdenes                   │
    │  └─ logs_eventos              │
    └──────────────────────────────┘


┌──────────────────────────────────────────────────────┐
│          SERVICIOS COMPLEMENTARIOS                   │
├──────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │  KAFKA BROKER    │  │  ELASTICSEARCH   │        │
│  │  (events)        │  │  (logs/búsqueda) │        │
│  └──────────────────┘  └──────────────────┘        │
│                                                      │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │  REDIS           │  │  SMTP Server     │        │
│  │  (cache/sessions)│  │  (emails)        │        │
│  └──────────────────┘  └──────────────────┘        │
│                                                      │
└──────────────────────────────────────────────────────┘


┌──────────────────────────────────────────────────────┐
│          MONITOREO Y LOGS                            │
├──────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │  PROMETHEUS      │  │  GRAFANA         │        │
│  │  (métricas)      │  │  (dashboards)    │        │
│  └──────────────────┘  └──────────────────┘        │
│                                                      │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │  ELK STACK       │  │  SENTRY          │        │
│  │  (logs)          │  │  (error tracking)│        │
│  └──────────────────┘  └──────────────────┘        │
│                                                      │
└──────────────────────────────────────────────────────┘


FLUJO DE DATOS:
1. Cliente → HTTPS → nginx (load balancer)
2. nginx → Gunicorn (múltiples instancias)
3. Gunicorn → Django ORM
4. Django → PostgreSQL (datos)
5. Django → Kafka (eventos)
6. Kafka → Consumidor (procesa)
7. Consumidor → LogEventos (BD)
8. Monitoreo: Prometheus → Grafana
```

---

## 8. Diagrama de Comunicación

**Descripción:** Interacción entre componentes del sistema

```
                    ┌─────────────────┐
                    │  CLIENTE FINAL  │
                    └────────┬────────┘
                             │ HTTP/HTTPS
                             ▼
        ┌────────────────────────────────────┐
        │        SERVIDOR WEB (Django)       │
        │  + DRF + Middleware                │
        ├────────────────────────────────────┤
        │                                    │
        │ 1. Recibe REQUEST                  │
        │ 2. Parsea datos                    │
        │ 3. Valida con Forms                │
        │ 4. Consulta MODELO                 │
        │ 5. Ejecuta LÓGICA                  │
        │                                    │
        └────┬───────┬────────────────┬──────┘
             │       │                │
        JSON │       │ HTML           │ JSON
        API  │       │ TEMPLATE       │ Response
             │       │                │
             ▼       ▼                ▼
        ┌────────┐ ┌────────┐  ┌─────────────┐
        │ Cliente│ │Producto│  │ LogEventos  │
        │ MODEL  │ │ MODEL  │  │    DB       │
        └────┬───┘ └────┬───┘  └─────────────┘
             │          │
             │          │ INSERT/UPDATE/DELETE
             │          │
             ▼          ▼
        ┌──────────────────────────┐
        │   SQLite/PostgreSQL      │
        │   (PERSIST DATA)         │
        └──────────────────────────┘


        COMUNICACIÓN CON KAFKA:
        
        ┌─────────────────────────────────┐
        │     EVENTO GENERADO             │
        │  (crear/editar/eliminar)        │
        └────────────┬────────────────────┘
                     │
                     │ JSON Message
                     ▼
        ┌──────────────────────────────────┐
        │  PRODUCTOR EVENTOS (eventos/)    │
        │  enviado_evento_kafka()          │
        └────────────┬────────────────────┘
                     │
                     │ Publish
                     ▼
        ┌──────────────────────────────────┐
        │      KAFKA BROKER                │
        │  • cliente_creado                │
        │  • producto_actualizado          │
        │  • orden_cancelada               │
        │  • ...                           │
        └────────────┬────────────────────┘
                     │
                     │ Subscribe
                     ▼
        ┌──────────────────────────────────┐
        │  CONSUMIDOR EVENTOS (manage/)    │
        │  consume_eventos.py              │
        │  ConsumidorEventos.run()         │
        └────────────┬────────────────────┘
                     │
                     │ Process Message
                     ▼
        ┌──────────────────────────────────┐
        │  Validar JSON                    │
        │  Parsear evento                  │
        │  Aplicar lógica                  │
        └────────────┬────────────────────┘
                     │
                     │ INSERT
                     ▼
        ┌──────────────────────────────────┐
        │  LogEventos.objects.create()     │
        │  (Guardar evento en BD)          │
        └──────────────────────────────────┘
```

---

## 9. Diagrama de Paquetes

**Descripción:** Estructura de módulos Python del proyecto

```
sistema_config/
├── settings.py ─────────────────────┬────────────────────────────┐
├── urls.py                          │ CONFIGURACIÓN GLOBAL       │
├── middleware.py ────────────────────┴────────────────────────────┘
├── wsgi.py
├── asgi.py
└── manage.py

core/ ◄─────────────────────────────┬────────────────────────────┐
├── __init__.py                      │ MODELOS PRINCIPALES        │
├── models.py                        │ (UsuarioSistema, Cliente,  │
├── admin.py                         │  Producto, Orden,          │
├── apps.py                          │  DetalleOrden, LogEventos) │
├── forms.py ────────────────────────┴────────────────────────────┘
└── migrations/
    └── 0001_initial.py

gestion/ ◄───────────────────────────┬────────────────────────────┐
├── __init__.py                      │ CRUD WEB                   │
├── views.py (30+ funciones)         │ (Templates + Forms)        │
├── urls.py                          │ Búsqueda, Filtrado,        │
├── forms.py (5 formularios)         │ Paginación                 │
├── templates/                       │                            │
│   ├── base.html                    │                            │
│   ├── index.html                   │                            │
│   ├── clientes/                    │                            │
│   ├── productos/                   │                            │
│   └── ordenes/                     │                            │
├── apps.py ─────────────────────────┴────────────────────────────┘
└── migrations/

api/ ◄──────────────────────────────┬────────────────────────────┐
├── __init__.py                      │ REST API                   │
├── serializers.py (6 serializers)   │ (ViewSets + Router)        │
├── views.py (4 ViewSets)            │ Swagger/ReDoc              │
├── urls.py (Router)                 │ Filtros y Búsqueda         │
├── permissions.py                   │                            │
├── apps.py ─────────────────────────┴────────────────────────────┘
└── migrations/

eventos/ ◄──────────────────────────┬────────────────────────────┐
├── __init__.py                      │ KAFKA INTEGRATION          │
├── productor.py                     │ Productor de eventos       │
├── consumidor.py                    │ Consumidor de eventos      │
├── apps.py                          │ Management command         │
├── management/                      │                            │
│   └── commands/                    │                            │
│       └── consume_eventos.py       │                            │
└── migrations/ ─────────────────────┴────────────────────────────┘

static/ ◄──────────────────────────┬────────────────────────────┐
├── css/                             │ ARCHIVOS ESTÁTICOS         │
├── js/                              │ Bootstrap, jQuery, etc.    │
├── images/                          │                            │
└── fonts/ ──────────────────────────┴────────────────────────────┘

media/ ◄────────────────────────────┬────────────────────────────┐
└── uploads/                         │ ARCHIVOS DE USUARIO        │
                                     │ Imágenes, documentos       │
                                     ├────────────────────────────┘

logs/ ◄──────────────────────────────┬────────────────────────────┐
├── django.log                       │ ARCHIVOS DE LOGS           │
├── errors.log                       │ Console, File handlers     │
└── eventos.log ──────────────────────┴────────────────────────────┘

.env ◄─────────────────────────────┬────────────────────────────┐
                                    │ CONFIGURACIÓN              │
db.sqlite3 ────────────────────────┤ BASE DE DATOS              │
requirements.txt ────────────────┤ DEPENDENCIAS               │
README.md ───────────────────────┤ DOCUMENTACIÓN              │
MANUAL.md ────────────────────────┤ MANUAL DE USUARIO          │
.gitignore ───────────────────────┴────────────────────────────┘


DEPENDENCIAS ENTRE PAQUETES:

core/ ◄────────────────────────────────┐
      │ define modelos                 │
      ▼                                │
gestion/ ──► usa modelos ◄─────────────┘
             + forms
             + views
      │
      ├──► templates/
      │    (renderiza vistas)
      │
      └──► eventos/ ──► Kafka
           (envía a Kafka)

api/ ──► usa modelos
    │    + serializers
    │    + viewsets
    │
    └──► DRF Router
         (genera API)

eventos/ ──► productor (envía a Kafka)
      │
      ├──► consumidor (recibe de Kafka)
      │
      └──► LogEventos (guarda en BD)
           (modelo en core/)

settings.py ──► configura TODO
    ├──► INSTALLED_APPS (core, gestion, api, eventos)
    ├──► LOGGING
    ├──► KAFKA_CONFIG
    └──► TEMPLATES/STATIC
```

---

## 📋 Leyenda de Símbolos

| Símbolo | Significado |
|---------|-----------|
| → | Relación, flujo, o dependencia |
| ◄ | Contiene o incluye |
| ├─ | Línea de estructura |
| └─ | Última línea de estructura |
| ▼ | Hacia abajo |
| ✓ | Estado completado/activo |
| ✗ | Estado cancelado/inactivo |
| FK → | Clave foránea |
| PK | Clave primaria |

---

## 🎨 Versionamiento de Diagramas

| Versión | Fecha | Cambios |
|---------|-------|---------|
| 1.0 | Dic 2024 | Versión inicial con todos 9 diagramas |

---

**Documentación UML - Sistema de Gestión Empresarial v1.0**  
Última actualización: Diciembre 2024

Para visualizar estos diagramas en línea, puedes usar:
- [PlantUML Online](http://www.plantuml.com/plantuml/uml)
- [Draw.io](https://app.diagrams.net/)
- [Miro](https://miro.com/)
