from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Producto


class ModulosWebTests(TestCase):
    def test_catalogo_publico_responde(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Catalogo deportivo')
        self.assertGreaterEqual(Producto.objects.count(), 1)

    def test_modulos_privados_requieren_login(self):
        for url_name in ['dashboard', 'pedidos']:
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, 302)
            self.assertIn('/login/', response['Location'])

    def test_usuario_autenticado_accede_a_privados(self):
        User.objects.create_user(username='admin_demo', password='Demo12345')
        self.client.login(username='admin_demo', password='Demo12345')

        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('pedidos')).status_code, 200)
