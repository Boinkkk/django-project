from django.contrib import admin
from .models import Article, Category, Product, ProductReview

# Register your models here.

admin.site.register(Article)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductReview)