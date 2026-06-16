from rest_framework import serializers
from .models import Restaurant, FoodItem, Review

class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ('id', 'restaurant', 'name', 'category', 'price', 'image', 'description', 'is_available')

class ReviewSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'user', 'user_username', 'restaurant', 'rating', 'comment', 'created_at')
        read_only_fields = ('id', 'user', 'created_at')

class RestaurantSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source='owner.username', read_only=True)
    food_items_count = serializers.IntegerField(source='food_items.count', read_only=True)

    class Meta:
        model = Restaurant
        fields = ('id', 'name', 'owner', 'owner_username', 'address', 'city', 'cuisine', 'image', 'rating', 'food_items_count')
        read_only_fields = ('id', 'rating')
