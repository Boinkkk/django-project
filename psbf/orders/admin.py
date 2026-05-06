from django.contrib import admin
from .models import Address, Cart, CartItem, Order, OrderItem, OrderStatusHistory, Courier

# Register your models here.
admin.site.register(Address)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(OrderStatusHistory)
admin.site.register(Courier)