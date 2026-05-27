from django.contrib import admin
from .models import *


@admin.register(Category)
class Category(admin.ModelAdmin):
    ...

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    ...