# apps/cart/models.py
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('آخر تحديث', auto_now=True)

    class Meta:
        app_label = 'cart' 
        db_table = 'carts'
        verbose_name = 'سلة تسوق'
        verbose_name_plural = 'سلات التسوق'

    def __str__(self):
        return f"سلة {self.user.username}"

    def get_total(self):
        return sum(item.total_price() for item in self.items.all())

    def get_item_count(self):
        return sum(item.quantity for item in self.items.all())

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    # استخدام السلسلة النصية بدلاً من الاستيراد المباشر
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.IntegerField('الكمية', default=1, validators=[MinValueValidator(1)])
    price_at_add = models.DecimalField('السعر عند الإضافة', max_digits=10, decimal_places=2)
    added_at = models.DateTimeField('تاريخ الإضافة', auto_now_add=True)

    class Meta:
        app_label = 'cart' 
        db_table = 'cart_items'
        verbose_name = 'عنصر سلة'
        verbose_name_plural = 'عناصر السلة'
        unique_together = [['cart', 'product']]

    def __str__(self):
        return f"{self.quantity} × {self.product.name}"

    def total_price(self):
        return self.quantity * self.price_at_add