from rest_framework import serializers
from .models import Order, OrderItem
# from apps.products.serializers import ProductSerializer  # لا حاجة لهذا السطر أساساً

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'quantity', 'unit_price', 'total_price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'status', 'total_amount', 'shipping_address',
            'shipping_phone', 'recipient_name', 'notes', 'items', 'created_at'
        ]
        read_only_fields = ['order_number', 'created_at']

class CreateOrderSerializer(serializers.Serializer):
    shipping_address = serializers.CharField()
    shipping_phone = serializers.CharField()
    recipient_name = serializers.CharField()
    notes = serializers.CharField(required=False, allow_blank=True)