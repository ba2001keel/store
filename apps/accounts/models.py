# apps/accounts/models.py
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField('رقم الهاتف', max_length=20, blank=True)
    total_orders = models.IntegerField('إجمالي الطلبات', default=0, validators=[MinValueValidator(0)])
    total_spent = models.DecimalField('إجمالي المشتريات', max_digits=10, decimal_places=2, default=0)
    last_order_date = models.DateTimeField('آخر طلب', blank=True, null=True)

    class Meta:
        app_label = 'accounts'  
        db_table = 'user_profiles'
        verbose_name = 'ملف مستخدم'
        verbose_name_plural = 'ملفات المستخدمين'

    def __str__(self):
        return f"ملف {self.user.username}"

class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    address_text = models.TextField('العنوان')
    city = models.CharField('المدينة', max_length=100, blank=True, null=True)
    phone = models.CharField('رقم الهاتف', max_length=20, blank=True, null=True)
    recipient_name = models.CharField('اسم المستلم', max_length=255, blank=True, null=True)
    is_default = models.BooleanField('العنوان الافتراضي', default=False)
    created_at = models.DateTimeField('تاريخ الإضافة', auto_now_add=True)

    class Meta:
        app_label = 'accounts'  
        db_table = 'addresses'
        verbose_name = 'عنوان'
        verbose_name_plural = 'العناوين'

    def __str__(self):
        return f"عنوان {self.user.username}"