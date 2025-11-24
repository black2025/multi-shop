from django.contrib import admin
from . import models


class OrderItemInline(admin.TabularInline):
    model = models.OrderItem


@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at', 'is_paid']
    list_filter = ['is_paid', 'created_at']
    list_editable = ['is_paid']
    search_fields = ['user__email', 'created_at', 'is_paid']
    inlines = [OrderItemInline]



class FilterByProductAdmin(admin.SimpleListFilter):
    product = 'product'
    parameter_name = 'product'
    def lookups(self, request, model_admin):
        return (
        ('tv', "TV"),
        ('phone', "Phone")
        )
    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(product=self.value())


@admin.register(models.DiscountCode)
class DiscountAdmin(admin.ModelAdmin):
    list_display = ['code', 'percent', 'created_at', 'expires']
    list_filter = ['expires', 'created_at']
    list_editable = ['expires']