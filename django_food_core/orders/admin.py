from django.contrib import admin
from .models import CourierType, Order

@admin.register(CourierType)
class CourierTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'address', 'courier_type', 'distance', 'total_cost', 'status', 'created_at')
    list_filter = ('status', 'courier_type')
    search_fields = ('address',)
    readonly_fields = ('total_cost', 'created_at')
