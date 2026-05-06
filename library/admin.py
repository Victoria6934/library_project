from django.contrib import admin
from .models import Читатель, Автор, Книга, КнигаАвтор, Экземпляр, Выдача, Штраф

admin.site.register(Читатель)
admin.site.register(Автор)
admin.site.register(Книга)
admin.site.register(КнигаАвтор)
admin.site.register(Экземпляр)
admin.site.register(Выдача)
admin.site.register(Штраф)