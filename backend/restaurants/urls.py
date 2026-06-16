from django.urls import path
from .views import (
    RestaurantListView, RestaurantDetailView, RestaurantMenuView,
    ReviewListCreateView, OwnerRestaurantListView,
    OwnerFoodItemListCreateView, OwnerFoodItemDetailView
)

urlpatterns = [
    # Customer/Public URLs
    path('', RestaurantListView.as_view(), name='restaurant-list'),
    path('<int:pk>/', RestaurantDetailView.as_view(), name='restaurant-detail'),
    path('<int:restaurant_id>/menu/', RestaurantMenuView.as_view(), name='restaurant-menu'),
    path('<int:restaurant_id>/reviews/', ReviewListCreateView.as_view(), name='restaurant-reviews'),

    # Owner Dashboard Management URLs
    path('owner/', OwnerRestaurantListView.as_view(), name='owner-restaurants'),
    path('owner/food-items/', OwnerFoodItemListCreateView.as_view(), name='owner-food-items'),
    path('owner/food-items/<int:pk>/', OwnerFoodItemDetailView.as_view(), name='owner-food-item-detail'),
]
