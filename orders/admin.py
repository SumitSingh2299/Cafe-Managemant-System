from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0 # Don't show extra blank forms

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'is_completed', 'total_price')
    list_filter = ('is_completed', 'created_at')
    inlines = [OrderItemInline]

admin.site.register(OrderItem) # Register OrderItem separately if needed, or just through inline