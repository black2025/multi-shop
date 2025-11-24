from django.contrib import admin
from . import models
from .models import Product, Information


# Register your models here.

class InfoAdmin(admin.StackedInline):
    model = Information

@admin.register(models.Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price',)
    inlines = [InfoAdmin]


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category', 'parent')
    prepopulated_fields = {'slug': ('category',)}


admin.site.register(models.Size)
admin.site.register(models.Color)