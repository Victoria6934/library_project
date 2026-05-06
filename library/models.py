from django.db import models


class Читатель(models.Model):
    ФИО = models.CharField(max_length=255)
    ИИН = models.CharField(max_length=12, unique=True)
    телефон = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    адрес = models.TextField()
    категория = models.CharField(max_length=100)

    def __str__(self):
        return self.ФИО

    class Meta:
        verbose_name = 'Читатель'
        verbose_name_plural = 'Читатели'


class Автор(models.Model):
    ФИО = models.CharField(max_length=255)
    страна = models.CharField(max_length=100)

    def __str__(self):
        return self.ФИО

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'


class Книга(models.Model):
    инв_номер = models.CharField(max_length=50, primary_key=True)
    ISBN = models.CharField(max_length=20, unique=True)
    название = models.CharField(max_length=255)
    год = models.IntegerField()
    издательство = models.CharField(max_length=255)
    язык = models.CharField(max_length=50)
    жанр = models.CharField(max_length=100)
    авторы = models.ManyToManyField(Автор, through='КнигаАвтор')

    def __str__(self):
        return self.название

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'


class КнигаАвтор(models.Model):
    книга = models.ForeignKey(Книга, on_delete=models.CASCADE)
    автор = models.ForeignKey(Автор, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Книга-Автор'
        verbose_name_plural = 'Книги-Авторы'
        unique_together = ('книга', 'автор')


class Экземпляр(models.Model):
    СОСТОЯНИЕ = [
        ('новая', 'Новая'),
        ('хорошее', 'Хорошее'),
        ('удовлетворительное', 'Удовлетворительное'),
        ('плохое', 'Плохое'),
    ]
    СТАТУС = [
        ('доступна', 'Доступна'),
        ('выдана', 'Выдана'),
        ('списана', 'Списана'),
    ]
    книга = models.ForeignKey(Книга, on_delete=models.CASCADE)
    состояние = models.CharField(max_length=50, choices=СОСТОЯНИЕ)
    место_хранения = models.CharField(max_length=100)
    статус = models.CharField(max_length=50, choices=СТАТУС, default='доступна')

    def __str__(self):
        return f'Экземпляр {self.id} — {self.книга.название}'

    class Meta:
        verbose_name = 'Экземпляр'
        verbose_name_plural = 'Экземпляры'


class Выдача(models.Model):
    читатель = models.ForeignKey(Читатель, on_delete=models.CASCADE)
    экземпляр = models.ForeignKey(Экземпляр, on_delete=models.CASCADE)
    дата_выдачи = models.DateField()
    дата_возврата_план = models.DateField()
    дата_возврата_факт = models.DateField(null=True, blank=True)
    штраф = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f'Выдача {self.id} — {self.читатель.ФИО}'

    class Meta:
        verbose_name = 'Выдача'
        verbose_name_plural = 'Выдачи'


class Штраф(models.Model):
    СТАТУС = [
        ('оплачен', 'Оплачен'),
        ('не оплачен', 'Не оплачен'),
    ]
    читатель = models.ForeignKey(Читатель, on_delete=models.CASCADE)
    причина = models.TextField()
    сумма = models.DecimalField(max_digits=10, decimal_places=2)
    дата = models.DateField()
    статус_оплаты = models.CharField(max_length=20, choices=СТАТУС, default='не оплачен')

    def __str__(self):
        return f'Штраф {self.id} — {self.читатель.ФИО}'

    class Meta:
        verbose_name = 'Штраф'
        verbose_name_plural = 'Штрафы'