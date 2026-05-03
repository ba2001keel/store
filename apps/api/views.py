from django.contrib.auth.models import User
from django.db.models import Sum
from rest_framework import filters, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from products.models import Product
from orders.models import Order
from .serializers import AdminProductSerializer, AdminOrderSerializer, AdminUserSerializer


class AdminProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().select_related('category').prefetch_related('images')
    serializer_class = AdminProductSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = None
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active', 'is_featured']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at', 'sold_count', 'stock']
    ordering = ['-created_at']


class AdminUserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().select_related('profile')
    serializer_class = AdminUserSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = None
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['username', 'email']
    ordering_fields = ['date_joined', 'username']
    ordering = ['-date_joined']


class AdminOrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().select_related('user').prefetch_related('items')
    serializer_class = AdminOrderSerializer
    permission_classes = [permissions.IsAdminUser]
    pagination_class = None
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['order_number', 'user__username', 'status', 'shipping_phone', 'recipient_name']
    ordering_fields = ['created_at', 'total_amount', 'status']
    ordering = ['-created_at']


class AdminDashboardView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        total_products = Product.objects.count()
        active_products = Product.objects.filter(is_active=True).count()
        low_stock = Product.objects.filter(stock__lte=5).count()
        total_users = User.objects.count()
        total_orders = Order.objects.count()
        total_sales = Order.objects.aggregate(total=Sum('total_amount'))['total'] or 0
        top_products = list(
            Product.objects.order_by('-sold_count')
            .values('id', 'name', 'stock', 'sold_count', 'price', 'offer_price')[:5]
        )

        return Response({
            'total_products': total_products,
            'active_products': active_products,
            'low_stock_products': low_stock,
            'total_users': total_users,
            'total_orders': total_orders,
            'total_sales_amount': float(total_sales),
            'top_products': top_products,
        })
