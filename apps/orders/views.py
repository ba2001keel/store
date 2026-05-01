from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import transaction
from .models import Order, OrderItem
from .serializers import OrderSerializer, CreateOrderSerializer
from cart.models import Cart
from products.models import Product

class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

class CreateOrderView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        cart = Cart.objects.get(user=request.user)
        cart_items = cart.items.select_related('product').all()
        
        if not cart_items.exists():
            return Response({'error': 'سلة التسوق فارغة'}, status=status.HTTP_400_BAD_REQUEST)
        
        # التحقق من المخزون
        for item in cart_items:
            if item.product.stock < item.quantity:
                return Response({
                    'error': f'المنتج {item.product.name} غير متوفر. المتوفر: {item.product.stock}'
                }, status=status.HTTP_400_BAD_REQUEST)
        
        # إنشاء الطلب
        order = Order.objects.create(
            order_number=f"ORD-{request.user.id}-{Order.objects.count() + 1}",
            user=request.user,
            total_amount=cart.get_total(),
            shipping_address=serializer.validated_data['shipping_address'],
            shipping_phone=serializer.validated_data['shipping_phone'],
            recipient_name=serializer.validated_data['recipient_name'],
            notes=serializer.validated_data.get('notes', '')
        )
        
        # إنشاء عناصر الطلب وتحديث المخزون
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                product_name=item.product.name,
                quantity=item.quantity,
                unit_price=item.price_at_add,
                total_price=item.total_price()
            )
            item.product.stock -= item.quantity
            item.product.save()
        
        # تحديث ملف المستخدم
        profile = request.user.profile
        profile.total_orders += 1
        profile.total_spent += order.total_amount
        profile.save()
        
        # مسح السلة
        cart_items.delete()
        
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)