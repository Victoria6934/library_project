from django import forms
from .models import Читатель, Автор, Книга, Экземпляр, Выдача, Штраф


class ЧитательФорма(forms.ModelForm):
    class Meta:
        model = Читатель
        fields = ['ФИО', 'ИИН', 'телефон', 'email', 'адрес', 'категория']
        widgets = {
            'ФИО': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Введите ФИО'}),
            'ИИН': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '12 цифр'}),
            'телефон': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+7...'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'email@example.com'}),
            'адрес': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 3}),
            'категория': forms.TextInput(attrs={'class': 'form-input'}),
        }


class КнигаФорма(forms.ModelForm):
    class Meta:
        model = Книга
        fields = ['инв_номер', 'ISBN', 'название', 'год', 'издательство', 'язык', 'жанр']
        widgets = {
            'инв_номер': forms.TextInput(attrs={'class': 'form-input'}),
            'ISBN': forms.TextInput(attrs={'class': 'form-input'}),
            'название': forms.TextInput(attrs={'class': 'form-input'}),
            'год': forms.NumberInput(attrs={'class': 'form-input'}),
            'издательство': forms.TextInput(attrs={'class': 'form-input'}),
            'язык': forms.TextInput(attrs={'class': 'form-input'}),
            'жанр': forms.TextInput(attrs={'class': 'form-input'}),
        }


class АвторФорма(forms.ModelForm):
    class Meta:
        model = Автор
        fields = ['ФИО', 'страна']
        widgets = {
            'ФИО': forms.TextInput(attrs={'class': 'form-input'}),
            'страна': forms.TextInput(attrs={'class': 'form-input'}),
        }


class ВыдачаФорма(forms.ModelForm):
    class Meta:
        model = Выдача
        fields = ['читатель', 'экземпляр', 'дата_выдачи', 'дата_возврата_план']
        widgets = {
            'дата_выдачи': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'дата_возврата_план': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }