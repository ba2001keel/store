from django.contrib.auth.models import User
from rest_framework import serializers
from products.models import Product
from products.serializers import ProductImageSerializer
from orders.models import Order, OrderItem


class AdminProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    current_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'category', 'category_name',
            'price', 'offer_price', 'current_price', 'stock', 'main_image',
            'is_active', 'is_featured', 'sold_count', 'images', 'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'images', 'created_at', 'updated_at', 'category_name', 'current_price']


class AdminUserSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source='profile.phone', read_only=True)
    total_orders = serializers.IntegerField(source='profile.total_orders', read_only=True)
    total_spent = serializers.DecimalField(source='profile.total_spent', max_digits=10, decimal_places=2, read_only=True)
    is_staff = serializers.BooleanField(read_only=False)
    is_superuser = serializers.BooleanField(read_only=False)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'is_active', 'is_staff', 'is_superuser',
            'date_joined', 'phone', 'total_orders', 'total_spent',
        ]
        read_only_fields = ['id', 'username', 'email', 'date_joined', 'phone', 'total_orders', 'total_spent']


class AdminOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'quantity', 'unit_price', 'total_price']


class AdminOrderSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    items = AdminOrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'user', 'status', 'total_amount',
            'shipping_address', 'shipping_phone', 'recipient_name', 'notes',
            'items', 'created_at',
        ]
        read_only_fields = ['id', 'order_number', 'user', 'total_amount', 'shipping_address', 'shipping_phone', 'recipient_name', 'notes', 'items', 'created_at']
