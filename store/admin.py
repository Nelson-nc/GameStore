from django.contrib import admin
from .models import Product, Publisher, Genre, Developer


admin.site.register(Product)
admin.site.register(Publisher)
admin.site.register(Genre)
admin.site.register(Developer)