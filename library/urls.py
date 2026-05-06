from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.index, name='index'),
    path('books/', views.books, name='books'),
    path('books/<str:pk>/edit/', views.book_edit, name='book_edit'),
    path('books/<str:pk>/delete/', views.book_delete, name='book_delete'),
    path('readers/', views.readers, name='readers'),
    path('readers/<int:pk>/edit/', views.reader_edit, name='reader_edit'),
    path('readers/<int:pk>/delete/', views.reader_delete, name='reader_delete'),
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
]