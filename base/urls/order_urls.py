from django.urls import path
from base.views import order_views as views


urlpatterns = [
    path('add/<int:pk>/', views.addToCart, name='add-to-cart'),
    path('remove/<int:pk>/', views.removeFromCart, name='remove-from-cart'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
]
