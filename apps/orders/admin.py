from django.contrib import admin
import orders.models as models
# Register your models here.
admin.site.register(models.Order)
admin.site.register(models.OrderItem)