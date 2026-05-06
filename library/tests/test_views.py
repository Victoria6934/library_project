from django.test import TestCase, Client
from django.urls import reverse
from library.models import Книга, Читатель
from users.models import CustomUser


class КнигиViewTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = CustomUser.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@test.com'
        )
        cls.книга = Книга.objects.create(
            инв_номер='КН-001',
            ISBN='978-5-17-090800-3',
            название='Мастер и Маргарита',
            год=1967,
            издательство='АСТ',
            язык='Русский',
            жанр='Роман'
        )

    def setUp(self):
        self.client = Client()

    def test_страница_книг_доступна(self):
        response = self.client.get(reverse('library:books'))
        self.assertEqual(response.status_code, 200)

    def test_страница_книг_использует_шаблон(self):
        response = self.client.get(reverse('library:books'))
        self.assertTemplateUsed(response, 'library/books.html')

    def test_книги_в_контексте(self):
        response = self.client.get(reverse('library:books'))
        self.assertIn('книги', response.context)

    def test_добавление_книги(self):
        response = self.client.post(reverse('library:books'), {
            'инв_номер': 'КН-002',
            'ISBN': '978-5-17-000000-1',
            'название': 'Война и мир',
            'год': 1869,
            'издательство': 'АСТ',
            'язык': 'Русский',
            'жанр': 'Роман',
        })
        self.assertEqual(Книга.objects.count(), 2)


class ЧитателиViewTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.читатель = Читатель.objects.create(
            ФИО='Иванов Иван Иванович',
            ИИН='123456789012',
            телефон='+7 700 123 4567',
            email='ivanov@test.com',
            адрес='г. Караганда',
            категория='Студент'
        )

    def test_страница_читателей_доступна(self):
        response = self.client.get(reverse('library:readers'))
        self.assertEqual(response.status_code, 200)

    def test_страница_читателей_использует_шаблон(self):
        response = self.client.get(reverse('library:readers'))
        self.assertTemplateUsed(response, 'library/readers.html')

    def test_читатели_в_контексте(self):
        response = self.client.get(reverse('library:readers'))
        self.assertIn('читатели', response.context)


class ПоискViewTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.книга = Книга.objects.create(
            инв_номер='КН-001',
            ISBN='978-5-17-090800-3',
            название='Мастер и Маргарита',
            год=1967,
            издательство='АСТ',
            язык='Русский',
            жанр='Роман'
        )

    def test_страница_поиска_доступна(self):
        response = self.client.get(reverse('library:search'))
        self.assertEqual(response.status_code, 200)

    def test_поиск_использует_шаблон(self):
        response = self.client.get(reverse('library:search'))
        self.assertTemplateUsed(response, 'library/search.html')

    def test_поиск_с_запросом(self):
        response = self.client.get(reverse('library:search'), {'q': ''})
        self.assertEqual(response.status_code, 200)
        self.assertIn('книги', response.context)