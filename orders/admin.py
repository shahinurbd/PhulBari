from django.contrib import admin
from .models import Order,Cart,CartItem,OrderItem

# Register your models here.

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user']

admin.site.register(CartItem)
admin.site.register(OrderItem)

