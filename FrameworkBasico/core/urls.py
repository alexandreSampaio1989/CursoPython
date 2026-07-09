from django.urls import path
from .views import index, contact, products, product

urlpatterns = [
    path('', index, name='index'),
    path('contact', contact, name='contact'),
    path('products', products, name='products_lst'),
    path('product/<int:pk>', product, name='product_detail'),
]