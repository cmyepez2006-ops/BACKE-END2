# Gestión segura de credenciales

Nunca subas usuarios ni contraseñas reales al repositorio.

Opciones seguras:

- Usar variables de entorno locales (`.env`) incluidas en `.gitignore`.
- Crear el superusuario localmente con `python manage.py createsuperuser`.
- Usar el comando provisto `python manage.py create_admin_from_env` que lee
  `ADMIN_USERNAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` del entorno.
- Si necesitas usar credenciales en CI/CD, almacénalas en **GitHub Secrets**
  (Settings → Secrets) y nunca en el código.

Ejemplos:

1) Crear superuser interactivo:

```powershell
python manage.py createsuperuser
```

2) Crear superuser desde variables de entorno (Windows PowerShell):

```powershell
$env:ADMIN_USERNAME='admin'; $env:ADMIN_EMAIL='admin@example.com'; $env:ADMIN_PASSWORD='MiPassSegura123!'; python manage.py create_admin_from_env
```

3) En Linux/macOS:

```bash
export ADMIN_USERNAME=admin
export ADMIN_EMAIL=admin@example.com
export ADMIN_PASSWORD='MiPassSegura123!'
python manage.py create_admin_from_env
```

Si quieres, puedo añadir instrucciones para usar GitHub Secrets y un workflow
de GitHub Actions que use las variables sin exponerlas.
