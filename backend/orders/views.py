from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.db.models import F, Sum
from restaurants.models import FoodItem
from .models import CartItem, Order, OrderItem
from .serializers import CartItemSerializer, OrderSerializer

# Cart Views (Authenticated Customers)
class CartListCreateView(generics.ListCreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CartItem.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        food_item_id = request.data.get('food_item')
        quantity = int(request.data.get('quantity', 1))
        food_item = get_object_or_404(FoodItem, id=food_item_id)

        if not food_item.is_available:
            return Response({"detail": "This item is currently unavailable."}, status=status.HTTP_400_BAD_REQUEST)

        # Check if item already exists in user's cart
        cart_item, created = CartItem.objects.get_or_create(
            user=request.user,
            food_item=food_item,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()

        serializer = self.get_serializer(cart_item)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class CartItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CartItemSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CartItem.objects.filter(user=self.request.user)

# Order Views (Authenticated Customers)
class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

    def create(self, request, *args, **kwargs):
        user = request.user
        cart_items = CartItem.objects.filter(user=user)
        
        if not cart_items.exists():
            return Response({"detail": "Your cart is empty. Cannot place an order."}, status=status.HTTP_400_BAD_REQUEST)

        delivery_address = request.data.get('delivery_address')
        payment_method = request.data.get('payment_method', 'COD')

        if not delivery_address:
            return Response({"detail": "Delivery address is required."}, status=status.HTTP_400_BAD_REQUEST)

        # Calculate total amount
        total_amount = sum([item.total_price for item in cart_items])

        # Simulated payment status
        payment_status = 'Pending'
        if payment_method == 'Card':
            payment_status = 'Completed'  # Instant dummy online payment success

        # Create the Order
        order = Order.objects.create(
            user=user,
            total_amount=total_amount,
            delivery_address=delivery_address,
            payment_method=payment_method,
            payment_status=payment_status,
            status='Pending'
        )

        # Create the Order Items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                food_item=item.food_item,
                quantity=item.quantity,
                price=item.food_item.price
            )

        # Clear the Cart
        cart_items.delete()

        serializer = self.get_serializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.user_type == 'owner':
            # Owners can see details of orders placed at their restaurants
            return Order.objects.filter(items__food_item__restaurant__owner=user).distinct()
        return Order.objects.filter(user=user)

# Owner Order Views
class OwnerOrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        if self.request.user.user_type != 'owner':
            return Order.objects.none()
        # Find all orders that contain food items belonging to the owner's restaurants
        return Order.objects.filter(items__food_item__restaurant__owner=self.request.user).distinct().order_by('-created_at')

class OwnerOrderUpdateStatusView(generics.UpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        if self.request.user.user_type != 'owner':
            return Order.objects.none()
        return Order.objects.filter(items__food_item__restaurant__owner=self.request.user).distinct()

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        status_val = request.data.get('status')
        payment_status_val = request.data.get('payment_status')

        if status_val:
            if status_val not in dict(Order.STATUS_CHOICES):
                return Response({"detail": "Invalid status value."}, status=status.HTTP_400_BAD_REQUEST)
            order.status = status_val

        if payment_status_val:
            if payment_status_val not in dict(Order.PAYMENT_STATUS_CHOICES):
                return Response({"detail": "Invalid payment status value."}, status=status.HTTP_400_BAD_REQUEST)
            order.payment_status = payment_status_val

        order.save()
        serializer = self.get_serializer(order)
        return Response(serializer.data)

class OwnerDashboardStatsView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        if request.user.user_type != 'owner':
            return Response({"detail": "Access denied. Restaurant Owner role required."}, status=status.HTTP_403_FORBIDDEN)

        # Get items belonging to owner's restaurants
        owner_items = OrderItem.objects.filter(food_item__restaurant__owner=request.user)

        total_orders = owner_items.values('order').distinct().count()
        total_revenue = owner_items.aggregate(revenue=Sum(F('price') * F('quantity')))['revenue'] or 0.00
        unique_customers = owner_items.values('order__user').distinct().count()

        return Response({
            "total_orders": total_orders,
            "total_revenue": float(total_revenue),
            "total_customers": unique_customers
        })
