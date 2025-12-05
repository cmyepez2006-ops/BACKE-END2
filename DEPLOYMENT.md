# 🚀 Guía de Despliegue - Sistema de Gestión Empresarial

**Versión:** 1.0.0  
**Última actualización:** Diciembre 2024

---

## 📑 Tabla de Contenidos

1. [Preparación del Servidor](#preparación-del-servidor)
2. [Instalación de Dependencias](#instalación-de-dependencias)
3. [Configuración Django](#configuración-django)
4. [Configuración de Base de Datos](#configuración-de-base-de-datos)
5. [Configuración de HTTPS](#configuración-de-https)
6. [Configuración de Gunicorn](#configuración-de-gunicorn)
7. [Configuración de Nginx](#configuración-de-nginx)
8. [Configuración de Kafka](#configuración-de-kafka)
9. [Monitoreo y Logs](#monitoreo-y-logs)
10. [Respaldo de Datos](#respaldo-de-datos)
11. [Actualización del Sistema](#actualización-del-sistema)

---

## 🖥️ Preparación del Servidor

### Requisitos Mínimos

- **OS:** Linux (Ubuntu 20.04 LTS o superior recomendado)
- **RAM:** 2 GB mínimo (4 GB recomendado)
- **Almacenamiento:** 10 GB mínimo
- **CPU:** 2 cores mínimo
- **Python:** 3.10 o superior

### Actualizar Sistema

```bash
# Ubuntu/Debian
sudo apt update
sudo apt upgrade -y
sudo apt install -y python3.11 python3.11-venv python3-pip
sudo apt install -y postgresql postgresql-contrib
sudo apt install -y nginx supervisor
sudo apt install -y git curl wget
```

### Crear Usuario de Aplicación

```bash
# Crear usuario para la aplicación
sudo useradd -m -s /bin/bash appuser

# Crear carpeta de la aplicación
sudo mkdir -p /var/www/sistema-gestion
sudo chown appuser:appuser /var/www/sistema-gestion

# Cambiar a ese usuario
sudo -u appuser -i
```

---

## 📦 Instalación de Dependencias

### Crear Virtual Environment

```bash
cd /var/www/sistema-gestion

# Crear venv
python3.11 -m venv venv
source venv/bin/activate

# Actualizar pip
pip install --upgrade pip setuptools wheel
```

### Clonar Repositorio

```bash
git clone https://github.com/tuusuario/sistema-gestion.git .
```

### Instalar Dependencias Python

```bash
pip install -r requirements.txt
```

### Verificar Instalación

```bash
python manage.py --version
# Debe mostrar: Django 4.2.8
```

---

## ⚙️ Configuración Django

### Variables de Entorno (.env)

```bash
# Crear archivo .env
nano .env
```

Contenido recomendado para producción:

```env
# Django
DEBUG=False
SECRET_KEY=your-very-secure-random-key-here
ALLOWED_HOSTS=tudominio.com,www.tudominio.com,api.tudominio.com

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=sistema_gestion
DB_USER=postgres
DB_PASSWORD=tu-password-seguro
DB_HOST=localhost
DB_PORT=5432

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_GROUP_ID=sistema-gestion-prod
KAFKA_OFFSET_RESET=earliest

# Email (si usas)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=tu-email@gmail.com
EMAIL_HOST_PASSWORD=tu-app-password

# Security
CSRF_TRUSTED_ORIGINS=https://tudominio.com,https://www.tudominio.com
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True

# Logging
LOG_LEVEL=INFO
```

### Generar SECRET_KEY Seguro

```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

### Coleccionar Archivos Estáticos

```bash
python manage.py collectstatic --noinput
```

### Ejecutar Migraciones

```bash
python manage.py migrate --noinput
```

### Crear Superusuario (Opcional)

```bash
python manage.py createsuperuser
# Sigue las instrucciones interactivas
```

---

## 🗄️ Configuración de Base de Datos

### Usar PostgreSQL en Producción

#### Instalación

```bash
# Instalar PostgreSQL
sudo apt install -y postgresql postgresql-contrib

# Iniciar servicio
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Acceder a postgres
sudo -u postgres psql
```

#### Crear Base de Datos

```sql
-- En la consola de PostgreSQL
CREATE DATABASE sistema_gestion;
CREATE USER django_user WITH PASSWORD 'password-seguro-aqui';

ALTER ROLE django_user SET client_encoding TO 'utf8';
ALTER ROLE django_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE django_user SET default_transaction_deferrable TO on;
ALTER ROLE django_user SET timezone TO 'UTC';

GRANT ALL PRIVILEGES ON DATABASE sistema_gestion TO django_user;
\q
```

#### Actualizar settings.py

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'sistema_gestion'),
        'USER': os.getenv('DB_USER', 'django_user'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
        'ATOMIC_REQUESTS': True,
        'CONN_MAX_AGE': 600,
    }
}
```

#### Instalar Adaptador PostgreSQL

```bash
pip install psycopg2-binary
```

---

## 🔐 Configuración de HTTPS

### Generar Certificado SSL (Let's Encrypt)

```bash
# Instalar Certbot
sudo apt install -y certbot python3-certbot-nginx

# Generar certificado
sudo certbot certonly --standalone -d tudominio.com -d www.tudominio.com

# Los certificados se guardan en:
# /etc/letsencrypt/live/tudominio.com/
```

### Generar Certificado Auto-Firmado (Pruebas)

```bash
# Generar clave privada
openssl genrsa -out /etc/ssl/private/servidor.key 2048

# Generar certificado
openssl req -new -x509 -key /etc/ssl/private/servidor.key \
  -out /etc/ssl/certs/servidor.crt -days 365

# Combinar en un archivo PEM (si es necesario)
cat /etc/ssl/private/servidor.key /etc/ssl/certs/servidor.crt \
  > /etc/ssl/private/servidor.pem
chmod 600 /etc/ssl/private/servidor.pem
```

### Renovación Automática (Let's Encrypt)

```bash
# Crear cron job para renovar automáticamente cada mes
sudo crontab -e

# Agregar:
0 0 1 * * certbot renew --quiet --post-hook "systemctl restart nginx"
```

---

## 🚀 Configuración de Gunicorn

### Crear archivo de configuración

```bash
nano /var/www/sistema-gestion/gunicorn_config.py
```

Contenido:

```python
"""
Configuración de Gunicorn para producción
"""
import multiprocessing

# IP y puerto
bind = "127.0.0.1:8000"
backlog = 2048

# Workers
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2

# Logging
accesslog = "/var/www/sistema-gestion/logs/gunicorn_access.log"
errorlog = "/var/www/sistema-gestion/logs/gunicorn_error.log"
loglevel = "info"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

# Procesos
preload_app = True
max_requests = 1000
max_requests_jitter = 50

# Señales
graceful_timeout = 30

# Encoding
raw_env = [
    "PYTHONUNBUFFERED=1",
]
```

### Crear servicio Systemd para Gunicorn

```bash
sudo nano /etc/systemd/system/gunicorn.service
```

Contenido:

```ini
[Unit]
Description=Gunicorn - Sistema de Gestión
After=network.target

[Service]
User=appuser
Group=www-data
WorkingDirectory=/var/www/sistema-gestion
Environment="PATH=/var/www/sistema-gestion/venv/bin"

ExecStart=/var/www/sistema-gestion/venv/bin/gunicorn \
    --config /var/www/sistema-gestion/gunicorn_config.py \
    --bind unix:/var/www/sistema-gestion/gunicorn.sock \
    sistema_config.wsgi:application

Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=gunicorn

[Install]
WantedBy=multi-user.target
```

### Habilitar y iniciar Gunicorn

```bash
sudo systemctl daemon-reload
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
sudo systemctl status gunicorn
```

---

## 🌐 Configuración de Nginx

### Crear archivo de configuración

```bash
sudo nano /etc/nginx/sites-available/sistema-gestion
```

Contenido:

```nginx
upstream gunicorn {
    server unix:/var/www/sistema-gestion/gunicorn.sock fail_timeout=0;
}

server {
    listen 80;
    listen [::]:80;
    server_name tudominio.com www.tudominio.com;

    # Redirigir HTTP a HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name tudominio.com www.tudominio.com;

    # Certificados SSL
    ssl_certificate /etc/letsencrypt/live/tudominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/tudominio.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Logging
    access_log /var/log/nginx/sistema-gestion_access.log combined;
    error_log /var/log/nginx/sistema-gestion_error.log warn;

    # Tamaño máximo de upload
    client_max_body_size 100M;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_min_length 1024;
    gzip_types text/plain text/css text/xml text/javascript 
               application/x-javascript application/xml+rss 
               application/javascript application/json;

    # Archivos estáticos
    location /static/ {
        alias /var/www/sistema-gestion/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # Archivos de media
    location /media/ {
        alias /var/www/sistema-gestion/media/;
        expires 7d;
        add_header Cache-Control "public";
    }

    # Proxy a Gunicorn
    location / {
        proxy_pass http://gunicorn;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # WebSocket (si aplica)
    location /ws/ {
        proxy_pass http://gunicorn;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Habilitar sitio

```bash
sudo ln -s /etc/nginx/sites-available/sistema-gestion \
           /etc/nginx/sites-enabled/

sudo nginx -t  # Verificar sintaxis
sudo systemctl restart nginx
```

---

## 📨 Configuración de Kafka

### Instalación

```bash
# Descargar Kafka
cd /opt
wget https://archive.apache.org/dist/kafka/3.5.1/kafka_2.13-3.5.1.tgz
tar -xzf kafka_2.13-3.5.1.tgz
mv kafka_2.13-3.5.1 kafka
sudo chown -R appuser:appuser /opt/kafka
```

### Crear Servicio Systemd para Kafka

```bash
sudo nano /etc/systemd/system/zookeeper.service
```

```ini
[Unit]
Description=Apache Zookeeper
After=network.target

[Service]
Type=simple
User=appuser
WorkingDirectory=/opt/kafka
ExecStart=/opt/kafka/bin/zookeeper-server-start.sh /opt/kafka/config/zookeeper.properties
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo nano /etc/systemd/system/kafka.service
```

```ini
[Unit]
Description=Apache Kafka
After=zookeeper.service

[Service]
Type=simple
User=appuser
WorkingDirectory=/opt/kafka
ExecStart=/opt/kafka/bin/kafka-server-start.sh /opt/kafka/config/server.properties
Restart=always

[Install]
WantedBy=multi-user.target
```

### Iniciar Servicios

```bash
sudo systemctl daemon-reload
sudo systemctl enable zookeeper kafka
sudo systemctl start zookeeper kafka
sudo systemctl status kafka
```

### Crear Topics

```bash
# Crear topics para eventos
/opt/kafka/bin/kafka-topics.sh --create \
  --bootstrap-server localhost:9092 \
  --topic cliente_creado \
  --partitions 3 \
  --replication-factor 1

/opt/kafka/bin/kafka-topics.sh --create \
  --bootstrap-server localhost:9092 \
  --topic orden_creada \
  --partitions 3 \
  --replication-factor 1

# Listar topics
/opt/kafka/bin/kafka-topics.sh --list \
  --bootstrap-server localhost:9092
```

---

## 📊 Monitoreo y Logs

### Configurar Logrotate

```bash
sudo nano /etc/logrotate.d/sistema-gestion
```

```
/var/www/sistema-gestion/logs/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 appuser www-data
    sharedscripts
    postrotate
        systemctl reload gunicorn > /dev/null 2>&1 || true
    endscript
}
```

### Monitoreo con htop

```bash
sudo apt install htop
htop

# Monitorar procesos Django/Gunicorn
htop -p $(pgrep -f gunicorn)
```

### Ver Logs

```bash
# Logs de Gunicorn
tail -f /var/www/sistema-gestion/logs/gunicorn_error.log
tail -f /var/www/sistema-gestion/logs/gunicorn_access.log

# Logs de Nginx
tail -f /var/log/nginx/sistema-gestion_error.log
tail -f /var/log/nginx/sistema-gestion_access.log

# Logs de la aplicación
tail -f /var/www/sistema-gestion/logs/django.log
tail -f /var/www/sistema-gestion/logs/errors.log

# Logs del sistema
sudo journalctl -u gunicorn -f
sudo journalctl -u kafka -f
```

---

## 💾 Respaldo de Datos

### Script de Respaldo Automático

```bash
nano /var/www/sistema-gestion/backup.sh
```

```bash
#!/bin/bash

BACKUP_DIR="/var/backups/sistema-gestion"
DB_NAME="sistema_gestion"
DB_USER="django_user"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Crear directorio si no existe
mkdir -p $BACKUP_DIR

# Respaldo de base de datos
pg_dump -U $DB_USER $DB_NAME | gzip > $BACKUP_DIR/db_$TIMESTAMP.sql.gz

# Respaldo de archivos media
tar -czf $BACKUP_DIR/media_$TIMESTAMP.tar.gz \
    /var/www/sistema-gestion/media/

# Respaldo de logs
tar -czf $BACKUP_DIR/logs_$TIMESTAMP.tar.gz \
    /var/www/sistema-gestion/logs/

# Borrar respaldos mayores a 30 días
find $BACKUP_DIR -type f -name "*.gz" -mtime +30 -delete

echo "Respaldo completado: $TIMESTAMP"
```

### Hacer ejecutable y programar

```bash
chmod +x /var/www/sistema-gestion/backup.sh

# Agregar a crontab para ejecutar diariamente a las 2 AM
sudo crontab -e

# Agregar:
0 2 * * * /var/www/sistema-gestion/backup.sh >> /var/www/sistema-gestion/logs/backup.log 2>&1
```

---

## 🔄 Actualización del Sistema

### Descargar Actualización

```bash
cd /var/www/sistema-gestion
git pull origin main
```

### Instalar Nuevas Dependencias

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Ejecutar Migraciones

```bash
python manage.py migrate
```

### Coleccionar Estáticos

```bash
python manage.py collectstatic --noinput
```

### Reiniciar Servicios

```bash
sudo systemctl restart gunicorn
sudo systemctl restart nginx
```

### Verificar

```bash
curl https://tudominio.com
```

---

## ⚠️ Checklist de Seguridad

- [ ] DEBUG = False en settings.py
- [ ] SECRET_KEY es única y fuerte
- [ ] ALLOWED_HOSTS está configurado correctamente
- [ ] SSL/HTTPS habilitado
- [ ] CSRF_TRUSTED_ORIGINS actualizado
- [ ] SESSION_COOKIE_SECURE = True
- [ ] CSRF_COOKIE_SECURE = True
- [ ] Firewall configurado (puertos 80, 443)
- [ ] Backups automáticos habilitados
- [ ] Monitoreo y alertas configurados
- [ ] Logs rotando correctamente
- [ ] Permisos de archivos correctos
- [ ] Database backup strategy en lugar
- [ ] Rate limiting configurado en Nginx
- [ ] Security headers establecidos

---

## 📞 Solución de Problemas

### Problema: Gunicorn no inicia

```bash
sudo systemctl status gunicorn
sudo journalctl -u gunicorn -n 50
```

### Problema: Nginx muestra 502 Bad Gateway

```bash
# Verificar que Gunicorn está corriendo
sudo systemctl status gunicorn

# Verificar socket
ls -la /var/www/sistema-gestion/gunicorn.sock

# Verificar permisos
ps aux | grep gunicorn
```

### Problema: Database connection error

```bash
# Verificar credenciales en .env
cat .env | grep DB_

# Verificar conexión a PostgreSQL
psql -U django_user -d sistema_gestion -h localhost
```

### Problema: Static files no se cargan

```bash
python manage.py collectstatic --noinput

# Verificar carpeta
ls -la staticfiles/
```

---

**Guía de Despliegue - Sistema de Gestión Empresarial v1.0**  
Última actualización: Diciembre 2024
