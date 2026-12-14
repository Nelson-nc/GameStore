from rest_framework import serializers
from .models import Order, OrderItem


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "user", "total_amount", "payment_reference", "shipping_address", "email", "status", "items", "created_at"]
        extra_kwargs = { "id": {"read_only": True}, "user": {"read_only": True}, "payment_refrence": {"read_only": True}, "status": {"read_only": True}, "total_amount": {"read_only": True} }


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["id", "order", "product", "quantity", "unit_price"]
        extra_kwargs = { "id": {"read_only": True}, "unit_price": {"read_only": True} }
