"""
URL configuration for food_delivery project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Explicitly import views for requested REST API endpoints
from accounts.views import RegisterView, MyTokenObtainPairView, UserProfileView
from restaurants.views import RestaurantListView, RestaurantDetailView, RestaurantMenuView, ReviewListCreateView
from orders.views import CartListCreateView, CartItemDetailView, OrderListCreateView, OrderDetailView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- App-level Modular URLs ---
    path('api/accounts/', include('accounts.urls')),
    path('api/restaurants/', include('restaurants.urls')),
    path('api/', include('orders.urls')), # will hook up api/cart/ and api/orders/
    
    # --- Exact REST API routes as requested ---
    path('api/register', RegisterView.as_view(), name='api-register'),
    path('api/register/', RegisterView.as_view(), name='api-register-slash'),
    path('api/login', MyTokenObtainPairView.as_view(), name='api-login'),
    path('api/login/', MyTokenObtainPairView.as_view(), name='api-login-slash'),
    path('api/restaurants', RestaurantListView.as_view(), name='api-restaurants'),
    path('api/restaurants/', RestaurantListView.as_view(), name='api-restaurants-slash'),
    path('api/menu/<int:restaurant_id>', RestaurantMenuView.as_view(), name='api-menu'),
    path('api/menu/<int:restaurant_id>/', RestaurantMenuView.as_view(), name='api-menu-slash'),
    path('api/cart/add', CartListCreateView.as_view(), name='api-cart-add'),
    path('api/cart/add/', CartListCreateView.as_view(), name='api-cart-add-slash'),
    path('api/cart', CartListCreateView.as_view(), name='api-cart-list'),
    path('api/cart/', CartListCreateView.as_view(), name='api-cart-list-slash'),
    path('api/order/create', OrderListCreateView.as_view(), name='api-order-create'),
    path('api/order/create/', OrderListCreateView.as_view(), name='api-order-create-slash'),
    path('api/orders', OrderListCreateView.as_view(), name='api-orders'),
    path('api/orders/', OrderListCreateView.as_view(), name='api-orders-slash'),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
