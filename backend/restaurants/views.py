from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Restaurant, FoodItem, Review
from .serializers import RestaurantSerializer, FoodItemSerializer, ReviewSerializer

class IsRestaurantOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == 'owner'

    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Restaurant):
            return obj.owner == request.user
        if isinstance(obj, FoodItem):
            return obj.restaurant.owner == request.user
        return False

# Customer/Public Views
class RestaurantListView(generics.ListAPIView):
    serializer_class = RestaurantSerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self):
        queryset = Restaurant.objects.all()
        search = self.request.query_params.get('search')
        cuisine = self.request.query_params.get('cuisine')
        min_rating = self.request.query_params.get('rating')
        location = self.request.query_params.get('location')
        city = self.request.query_params.get('city')

        if search:
            queryset = queryset.filter(name__icontains=search)
        if cuisine:
            queryset = queryset.filter(cuisine__iexact=cuisine)
        if min_rating:
            try:
                queryset = queryset.filter(rating__gte=float(min_rating))
            except ValueError:
                pass
        if location:
            queryset = queryset.filter(address__icontains=location)
        if city:
            queryset = queryset.filter(city__icontains=city)
            
        return queryset

class RestaurantDetailView(generics.RetrieveAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = (permissions.AllowAny,)

class RestaurantMenuView(generics.ListAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self):
        restaurant_id = self.kwargs.get('restaurant_id')
        return FoodItem.objects.filter(restaurant_id=restaurant_id, is_available=True)

class ReviewListCreateView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        restaurant_id = self.kwargs.get('restaurant_id')
        return Review.objects.filter(restaurant_id=restaurant_id).order_by('-created_at')

    def perform_create(self, serializer):
        restaurant_id = self.kwargs.get('restaurant_id')
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        serializer.save(user=self.request.user, restaurant=restaurant)
        
        # Recalculate average rating for the restaurant
        reviews = Review.objects.filter(restaurant=restaurant)
        avg_rating = sum([r.rating for r in reviews]) / len(reviews)
        restaurant.rating = round(avg_rating, 2)
        restaurant.save()

# Owner Management Views
class OwnerRestaurantListView(generics.ListCreateAPIView):
    serializer_class = RestaurantSerializer
    permission_classes = (IsRestaurantOwner,)

    def get_queryset(self):
        return Restaurant.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class OwnerFoodItemListCreateView(generics.ListCreateAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = (IsRestaurantOwner,)

    def get_queryset(self):
        # Return food items for all restaurants owned by the current owner
        return FoodItem.objects.filter(restaurant__owner=self.request.user)

    def create(self, request, *args, **kwargs):
        restaurant_id = request.data.get('restaurant')
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        # Check that this owner owns the restaurant
        if restaurant.owner != request.user:
            return Response({"detail": "You do not own this restaurant."}, status=status.HTTP_403_FORBIDDEN)
        return super().create(request, *args, **kwargs)

class OwnerFoodItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = (IsRestaurantOwner,)
    
    def get_queryset(self):
        return FoodItem.objects.filter(restaurant__owner=self.request.user)
