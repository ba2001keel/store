# apps/products/models.py
from django.db import models
from django.core.validators import MinValueValidator

class Category(models.Model):
    name = models.CharField('اسم التصنيف', max_length=100)
    slug = models.SlugField('الرابط', unique=True, max_length=120, allow_unicode=True)
    description = models.TextField('الوصف', blank=True, null=True)
    is_active = models.BooleanField('نشط', default=True)
    created_at = models.DateTimeField('تاريخ الإضافة', auto_now_add=True)

    class Meta:
        app_label = 'products'
        db_table = 'categories'
        verbose_name = 'تصنيف'
        verbose_name_plural = 'التصنيفات'

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField('اسم المنتج', max_length=255)
    slug = models.SlugField('الرابط', unique=True, max_length=260, allow_unicode=True)
    description = models.TextField('الوصف', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    price = models.DecimalField('السعر', max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    offer_price = models.DecimalField('سعر العرض', max_digits=10, decimal_places=2, blank=True, null=True)
    stock = models.IntegerField('المخزون', default=0, validators=[MinValueValidator(0)])
    main_image = models.TextField('الصورة الرئيسية', blank=True, null=True)
    is_active = models.BooleanField('نشط', default=True)
    is_featured = models.BooleanField('مميز', default=False)
    sold_count = models.IntegerField('عدد المبيعات', default=0)
    created_at = models.DateTimeField('تاريخ الإضافة', auto_now_add=True)
    updated_at = models.DateTimeField('آخر تحديث', auto_now=True)

    class Meta:
        app_label = 'products'
        db_table = 'products'
        verbose_name = 'منتج'
        verbose_name_plural = 'المنتجات'

    def __str__(self):
        return self.name

    @property
    def current_price(self):
        return self.offer_price if self.offer_price else self.price

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image_url = models.TextField('رابط الصورة')
    sort_order = models.IntegerField('ترتيب العرض', default=0)
    created_at = models.DateTimeField('تاريخ الإضافة', auto_now_add=True)

    class Meta:
        app_label = 'products'
        db_table = 'product_images'
        verbose_name = 'صورة منتج'
        verbose_name_plural = 'صور المنتجات'