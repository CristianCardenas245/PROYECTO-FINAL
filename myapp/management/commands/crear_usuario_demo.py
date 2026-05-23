from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea un superusuario demo para entrar a los modulos privados.'

    def handle(self, *args, **options):
        User = get_user_model()
        usuario, creado = User.objects.get_or_create(
            username='admin_demo',
            defaults={
                'email': 'admin_demo@example.com',
                'is_staff': True,
                'is_superuser': True,
            },
        )
        if creado:
            usuario.set_password('Demo12345')
            usuario.save()
            self.stdout.write(self.style.SUCCESS('Usuario demo creado: admin_demo / Demo12345'))
        else:
            self.stdout.write('El usuario demo ya existe.')
