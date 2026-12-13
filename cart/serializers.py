from rest_framework import serializers
from .models import Cart, CartItem
from store.models import Product


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ["id", "cart", "product", "quantity", "unit_price"]
        extra_kwargs = { "id": {"read_only": True}, "unit_price": {"read_only": True}}


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ["id", "user", "items"]
