from django.test import TestCase
from library.models import Читатель, Автор, Книга, Экземпляр, Выдача, Штраф
from datetime import date


class ЧитательModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.читатель = Читатель.objects.create(
            ФИО='Иванов Иван Иванович',
            ИИН='123456789012',
            телефон='+7 700 123 4567',
            email='ivanov@test.com',
            адрес='г. Караганда, ул. Ленина, 1',
            категория='Студент'
        )

    def test_читатель_создан(self):
        self.assertEqual(self.читатель.ФИО, 'Иванов Иван Иванович')
        self.assertEqual(self.читатель.ИИН, '123456789012')
        self.assertEqual(self.читатель.категория, 'Студент')

    def test_str_читателя(self):
        self.assertEqual(str(self.читатель), 'Иванов Иван Иванович')

    def test_уникальность_ИИН(self):
        with self.assertRaises(Exception):
            Читатель.objects.create(
                ФИО='Петров Пётр Петрович',
                ИИН='123456789012',
                email='petrov@test.com',
                телефон='+7 700 000 0000',
                адрес='г. Астана',
                категория='Студент'
            )


class КнигаModelTest(TestCase):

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

    def test_книга_создана(self):
        self.assertEqual(self.книга.название, 'Мастер и Маргарита')
        self.assertEqual(self.книга.год, 1967)
        self.assertEqual(self.книга.жанр, 'Роман')

    def test_str_книги(self):
        self.assertEqual(str(self.книга), 'Мастер и Маргарита')

    def test_уникальность_ISBN(self):
        with self.assertRaises(Exception):
            Книга.objects.create(
                инв_номер='КН-002',
                ISBN='978-5-17-090800-3',
                название='Другая книга',
                год=2000,
                издательство='АСТ',
                язык='Русский',
                жанр='Роман'
            )


class АвторModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.автор = Автор.objects.create(
            ФИО='Булгаков Михаил Афанасьевич',
            страна='Россия'
        )

    def test_автор_создан(self):
        self.assertEqual(self.автор.ФИО, 'Булгаков Михаил Афанасьевич')
        self.assertEqual(self.автор.страна, 'Россия')

    def test_str_автора(self):
        self.assertEqual(str(self.автор), 'Булгаков Михаил Афанасьевич')