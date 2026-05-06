from django.test import TestCase, Client
from django.urls import reverse
from users.models import CustomUser


class АутентификацияTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = CustomUser.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@test.com',
            role='employee'
        )
        cls.admin = CustomUser.objects.create_superuser(
            username='admin',
            password='adminpass123',
            email='admin@test.com'
        )

    def setUp(self):
        self.client = Client()

    def test_вход_с_верными_данными(self):
        response = self.client.post(reverse('users:login'), {
            'username': 'testuser',
            'password': 'testpass123',
        })
        self.assertRedirects(response, reverse('library:index'))

    def test_вход_с_неверными_данными(self):
        response = self.client.post(reverse('users:login'), {
            'username': 'testuser',
            'password': 'неверный_пароль',
        })
        self.assertEqual(response.status_code, 200)

    def test_dashboard_требует_авторизации(self):
        response = self.client.get(reverse('users:dashboard'))
        self.assertRedirects(
            response,
            f"{reverse('users:login')}?next={reverse('users:dashboard')}"
        )

    def test_dashboard_доступен_авторизованному(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('users:dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_отчёты_недоступны_без_прав(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('users:reports'))
        self.assertEqual(response.status_code, 403)

    def test_отчёты_доступны_с_правами(self):
        from django.contrib.auth.models import Permission
        perm = Permission.objects.get(codename='can_view_reports')
        self.user.user_permissions.add(perm)
        self.user = CustomUser.objects.get(pk=self.user.pk)
        self.client.force_login(self.user)
        response = self.client.get(reverse('users:reports'))
        self.assertEqual(response.status_code, 200)

    def test_выход(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('users:logout'))
        self.assertRedirects(response, reverse('users:login'))