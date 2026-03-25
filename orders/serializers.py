from django.db import transaction
from rest_framework import serializers
from .models import *
from products.serializers import ProductSerializer
from cart.models import Cart, CartItem

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price_purchased', 'added_at']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'total_price', 'created_at', 'updated_at', 'items']

class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status']

class OrderCreateSerializer(serializers.ModelSerializer):
    cart_id = serializers.UUIDField(write_only=True)

    def validate_cart__id(self, cart_id):
        if not Cart.objects.filter(id=cart_id).exists():
            raise serializers.ValidationError("Cart with the given ID does not exist.")
        if Cart.objects.get(id=cart_id).items.count() == 0:
            raise serializers.ValidationError("Cart is empty.")
        return cart_id

    def save (self, **kwargs):
        with transaction.atomic():
            cart_id = self.validated_data[cart_id]

            (customer, created) = Order.objects.get_or_create(user_id = self.context['user_id'])
            order = Order.objects.create(customer = customer)

            cart_items = CartItem.objects.select_related('product').filter(cart_id = cart_id)
            order_items = [
                OrderItem(
                    order = order,
                    product = item.product,
                    quantity = item.quantity,
                    price_purchased = item.product.price
                ) for item in cart_items
            ]

            OrderItem.objects.bulk_create(order_items)
            Cart.objects.filter(id = cart_id).delete()

            return order