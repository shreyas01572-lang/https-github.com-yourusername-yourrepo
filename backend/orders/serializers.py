from rest_framework import serializers
from .models import CartItem, Order, OrderItem
from restaurants.serializers import FoodItemSerializer

class CartItemSerializer(serializers.ModelSerializer):
    food_item_details = FoodItemSerializer(source='food_item', read_only=True)
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = CartItem
        fields = ('id', 'user', 'food_item', 'food_item_details', 'quantity', 'total_price')
        read_only_fields = ('id', 'user')

class OrderItemSerializer(serializers.ModelSerializer):
    food_item_name = serializers.CharField(source='food_item.name', read_only=True)
    food_item_restaurant_name = serializers.CharField(source='food_item.restaurant.name', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ('id', 'food_item', 'food_item_name', 'food_item_restaurant_name', 'quantity', 'price')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = (
            'id', 'user', 'user_username', 'total_amount', 'status', 
            'payment_method', 'payment_status', 'delivery_address', 
            'created_at', 'items'
        )
        read_only_fields = ('id', 'user', 'total_amount', 'created_at', 'items')
