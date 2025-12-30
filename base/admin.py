from django.contrib import admin
from .models import *

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'countInStock', 'category', 'rating', 'createdAt')
    list_editable = ('price', 'countInStock')
    search_fields = ('name', 'category', 'brand')
    list_filter = ('category', 'brand')

class OrderAdmin(admin.ModelAdmin):
    list_display = ('_id', 'user', 'totalPrice', 'isPaid', 'isDelivered', 'createdAt')
    list_filter = ('isPaid', 'isDelivered')
    search_fields = ('_id', 'user__username')

admin.site.register(Product, ProductAdmin)
admin.site.register(Review)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem)
admin.site.register(ShippingAddress)
