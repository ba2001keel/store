# apps/orders/models.py
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Order(models.Model):
    ORDER_STATUS = [
        ('pending', 'قيد الانتظار'),
        ('confirmed', 'تم التأكيد'),
        ('delivered', 'تم التوصيل'),
        ('cancelled', 'ملغي'),
    ]

    order_number = models.CharField('رقم الطلب', max_length=20, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField('الحالة', max_length=20, choices=ORDER_STATUS, default='pending')
    total_amount = models.DecimalField('الإجمالي', max_digits=10, decimal_places=2)
    shipping_address = models.TextField('عنوان التوصيل')
    shipping_phone = models.CharField('هاتف التوصيل', max_length=20)
    recipient_name = models.CharField('اسم المستلم', max_length=255)
    notes = models.TextField('ملاحظات', blank=True)
    created_at = models.DateTimeField('تاريخ الطلب', auto_now_add=True)

    class Meta:
        app_label = 'orders'
        db_table = 'orders'
        verbose_name = 'طلب'
        verbose_name_plural = 'الطلبات'

    def __str__(self):
        return f"طلب {self.order_number}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    # استخدام السلسلة النصية بدلاً من الاستيراد المباشر
    product = models.ForeignKey('products.Product', on_delete=models.SET_NULL, null=True)
    product_name = models.CharField('اسم المنتج', max_length=255)
    quantity = models.IntegerField('الكمية', validators=[MinValueValidator(1)])
    unit_price = models.DecimalField('سعر الوحدة', max_digits=10, decimal_places=2)
    total_price = models.DecimalField('الإجمالي', max_digits=10, decimal_places=2)

    class Meta:
        app_label = 'orders'
        db_table = 'order_items'
        verbose_name = 'عنصر طلب'
        verbose_name_plural = 'عناصر الطلب'

    def __str__(self):
        return f"{self.quantity} × {self.product_name}"