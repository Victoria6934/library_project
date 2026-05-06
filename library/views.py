from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.postgres.search import SearchVector, TrigramSimilarity
from .models import Читатель, Книга, Автор
from .forms import ЧитательФорма, КнигаФорма, АвторФорма


def index(request):
    context = {
        'title': 'Главная',
        'welcome_text': 'Добро пожаловать в систему управления библиотекой «Свет знаний»',
    }
    return render(request, 'library/index.html', context)


def books(request):
    книги = Книга.objects.all()
    форма = КнигаФорма()
    if request.method == 'POST':
        форма = КнигаФорма(request.POST)
        if форма.is_valid():
            форма.save()
            return redirect('library:books')
    context = {'title': 'Книги', 'книги': книги, 'форма': форма}
    return render(request, 'library/books.html', context)


def book_edit(request, pk):
    книга = get_object_or_404(Книга, pk=pk)
    форма = КнигаФорма(instance=книга)
    if request.method == 'POST':
        форма = КнигаФорма(request.POST, instance=книга)
        if форма.is_valid():
            форма.save()
            return redirect('library:books')
    context = {'title': 'Редактировать книгу', 'форма': форма}
    return render(request, 'library/form.html', context)


def book_delete(request, pk):
    книга = get_object_or_404(Книга, pk=pk)
    if request.method == 'POST':
        книга.delete()
        return redirect('library:books')
    context = {'title': 'Удалить книгу', 'объект': книга}
    return render(request, 'library/confirm_delete.html', context)


def readers(request):
    читатели = Читатель.objects.all()
    форма = ЧитательФорма()
    if request.method == 'POST':
        форма = ЧитательФорма(request.POST)
        if форма.is_valid():
            форма.save()
            return redirect('library:readers')
    context = {'title': 'Читатели', 'читатели': читатели, 'форма': форма}
    return render(request, 'library/readers.html', context)


def reader_edit(request, pk):
    читатель = get_object_or_404(Читатель, pk=pk)
    форма = ЧитательФорма(instance=читатель)
    if request.method == 'POST':
        форма = ЧитательФорма(request.POST, instance=читатель)
        if форма.is_valid():
            форма.save()
            return redirect('library:readers')
    context = {'title': 'Редактировать читателя', 'форма': форма}
    return render(request, 'library/form.html', context)


def reader_delete(request, pk):
    читатель = get_object_or_404(Читатель, pk=pk)
    if request.method == 'POST':
        читатель.delete()
        return redirect('library:readers')
    context = {'title': 'Удалить читателя', 'объект': читатель}
    return render(request, 'library/confirm_delete.html', context)


def about(request):
    context = {'title': 'О библиотеке'}
    return render(request, 'library/about.html', context)


def search(request):
    запрос = request.GET.get('q', '')
    книги = []
    читатели = []
    if запрос:
        книги = Книга.objects.annotate(
            similarity=TrigramSimilarity('название', запрос)
        ).filter(similarity__gt=0.1).order_by('-similarity')
        читатели = Читатель.objects.annotate(
            similarity=TrigramSimilarity('ФИО', запрос)
        ).filter(similarity__gt=0.1).order_by('-similarity')
    context = {
        'title': 'Поиск',
        'запрос': запрос,
        'книги': книги,
        'читатели': читатели,
    }
    return render(request, 'library/search.html', context)