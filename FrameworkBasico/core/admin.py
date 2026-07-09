from django.contrib import admin

from .models import Product, Client, Person, Address

admin.site.register(Product)
admin.site.register(Client)
admin.site.register(Person)
admin.site.register(Address)