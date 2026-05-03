from django.contrib import admin
import products.models as models
# Register your models here.
models.Category
admin.site.register(models.Category)
admin.site.register(models.Product)
admin.site.register(models.ProductImage)