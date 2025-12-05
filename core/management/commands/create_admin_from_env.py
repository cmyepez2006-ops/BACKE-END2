from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import os


class Command(BaseCommand):
    help = "Crea un superusuario usando las variables de entorno ADMIN_USERNAME, ADMIN_EMAIL, ADMIN_PASSWORD. No guarde credenciales en el repo."

    def handle(self, *args, **options):
        User = get_user_model()
        username = os.environ.get('ADMIN_USERNAME')
        email = os.environ.get('ADMIN_EMAIL')
        password = os.environ.get('ADMIN_PASSWORD')

        if not username or not email or not password:
            self.stdout.write(self.style.ERROR('Faltan variables de entorno. Asegúrate de definir ADMIN_USERNAME, ADMIN_EMAIL y ADMIN_PASSWORD.'))
            return

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"El usuario '{username}' ya existe. No se creó ninguno nuevo."))
            return

        User.objects.create_superuser(username=username, email=email, password=password)
        self.stdout.write(self.style.SUCCESS(f"Superusuario '{username}' creado con éxito."))
