from django.contrib import admin
import cart.models as models
# Register your models here.
admin.site.register(models.Cart)
admin.site.register(models.CartItem)
