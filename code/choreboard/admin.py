from django.contrib import admin

# Register your models here.

from .models import Chore,Doer,ChoreCategory

admin.site.register(ChoreCategory)
admin.site.register(Chore)
admin.site.register(Doer)
