import hmac
import hashlib
import json
from django.db import transaction
from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order, OrderItem
from .serializers import OrderSerializer


class PlaceOrder(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        email = request.data.get("email") if request.data.get("email") else user.email

        cart = user.cart
        if cart is None:
            cart = user.cart.create()

        shipping_address = request.data.get("shipping_address")
        if shipping_address is None:
            return Response({"detail": {"shipping_address": ["this field is required"]}}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            total_amount = 0
            order = Order.objects.create(user=user, shipping_address=shipping_address, email=email, status="PENDING")

            for item in cart.items:
                OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity, unit_price=item.unit_price)
                total = item.unit_price * item.quantity

            cart.items.all().delete()
            order.total_amount = total_amount
            order.save()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class GenSignature(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, order_id):
        order = Order.objects.get(id=order_id)

        if order is None:
            return Response({"detail": "order not found"}, status=status.HTTP_404_NOT_FOUND)

        secret = settings.PAYMENT_SIGNATURE_SECRET
        payload = json.dump({
            "event": "charge.success",
            "data": {
                "amount": order.total_amount,
                "currency": "USD",
                "metadata": { "order_id": order_id }
            }
        })

        signature = hmac.new(bytes(secret, "utf-8"),msg=bytes(payload, "utf-8"),digestmod=hashlib.sha256).hexdigest()

        return Response({"X-Payment-Signature": signature}, status=status.HTTP_200_OK)


@csrf_exempt
def checkoutView(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    
    payment_signature = request.headers.get('X-Payment-Signature')
    if not payment_signature:
        return HttpResponse(status=401)

    computed_signature = hmac.new(bytes(settings.PAYMENT_SIGNATURE_SECRET, 'utf-8'), msg=request.body, digestmod=hashlib.sha256).hexdigest()
    if not hmac.compare_digest(computed_signature, payment_signature):
        return HttpResponse(status=401)

    try:
        payload = json.loads(request.body)
    except ValueError:
        return HttpResponse(status=400)

    event_type = payload.get('event')

    if event_type == 'charge.success':
        data = payload.get('data', {})
        metadata = data.get('metadata', {})
        order_id = metadata.get('order_id')

        if order_id:
            try:
                with transaction.atomic():
                    order = Order.objects.select_for_update().get(id=order_id, status='PENDING')
                    order.status = 'PAID'
                    order.save()
            except Order.DoesNotExist:
                print(f"webhook recieved for non-existent or processed ticket: {ticket_id}")

    return HttpResponse(status=200)

# /order/:id/cancle  -- cancle order and refund cashj

# /order/:id        -- view your order
