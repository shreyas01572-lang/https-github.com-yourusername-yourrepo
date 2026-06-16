from django.urls import path
from .views import (
    CartListCreateView, CartItemDetailView,
    OrderListCreateView, OrderDetailView,
    OwnerOrderListView, OwnerOrderUpdateStatusView, OwnerDashboardStatsView
)

urlpatterns = [
    # Cart APIs (Customer)
    path('cart/', CartListCreateView.as_view(), name='cart-list-create'),
    path('cart/item/<int:pk>/', CartItemDetailView.as_view(), name='cart-item-detail'),

    # Order APIs (Customer)
    path('orders/', OrderListCreateView.as_view(), name='order-list-create'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),

    # Owner Dashboard Order Management APIs
    path('owner/orders/', OwnerOrderListView.as_view(), name='owner-orders'),
    path('owner/orders/<int:pk>/', OwnerOrderUpdateStatusView.as_view(), name='owner-order-update'),
    path('owner/stats/', OwnerDashboardStatsView.as_view(), name='owner-stats'),
]
