from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from store.models import Product


class ShowCart(APIView):
    premission_classes = [IsAuthenticated]

    def get(self, request):
        cart = Cart.objects.get(user=self.request.user)
        
        if cart is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CreateCartItem(APIView):
    premission_classes = [IsAuthenticated]

    def post(self, request):
        quantity = request.data.get("quantity")
        cart = Cart.objects.get(user=request.user)
        product = Product.objects.get(pk=request.data.get("product"))

        if cart is None:
            return Response({"details": "cart not found please contact the devs"}, status=status.HTTP_404_NOT_FOUND)

        if product is None:
            return Response({"details": "product you are adding is not available"}, status=status.HTTP_404_NOT_FOUND)

        if CartItem.objects.filter(cart=cart, product=product):
            item = CartItem.objects.get(cart=cart, product=product)
            serializer = CartItemSerializer(item)
            return Response(serializer.data, status=status.HTTP_200_OK)

        item = CartItem.objects.create(cart=cart, product=product, quantity=quantity, unit_price=product.price)
        serializer = CartItemSerializer(item)

        return Response(serializer.data, status=status.HTTP_200_OK)



class UpdateDeleteCartItem(APIView):
    permission_classes = [IsAuthenticated]
    
    def put(self, request, pk):
        cart = Cart.objects.get(user=request.user)
        item = CartItem.objects.get(pk=pk, cart=cart)
        quantity = request.data.get("quantity")

        if item is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        if not quantity:
            return Response({"details": {"quantity": ["This field is required."]}}, status=status.HTTP_400_BAD_REQUEST)

        item.quantity = quantity
        item.save()
        serializer = CartItemSerializer(item)

        return Response(serializer.data, status=status.HTTP_200_OK)


    def delete(self, request, pk):
        cart = Cart.objects.get(user=request.user)
        item = CartItem.objects.get(pk=pk, cart=cart)

        if item is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ClearCart(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        cart = Cart.objects.get(user=request.user)
        cart.items.all().delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

