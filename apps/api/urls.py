from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AdminDashboardView,
    AdminOrderViewSet,
    AdminProductViewSet,
    AdminUserViewSet,
)

router = DefaultRouter()
router.register('admin/products', AdminProductViewSet, basename='admin-products')
router.register('admin/users', AdminUserViewSet, basename='admin-users')
router.register('admin/orders', AdminOrderViewSet, basename='admin-orders')

urlpatterns = [
    path('auth/', include('accounts.urls')),
    path('products/', include('products.urls')),
    path('cart/', include('cart.urls')),
    path('orders/', include('orders.urls')),
    path('', include(router.urls)),
    path('admin/overview/', AdminDashboardView.as_view(), name='admin-overview'),
]