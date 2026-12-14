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
from cart.models import Cart


class PlaceOrder(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        email = request.data.get("email") or user.email

        shipping_address = request.data.get("shipping_address")
        if not shipping_address or len(str(shipping_address).strip()) <= 1:
            return Response(
                {"shipping_address": ["this field is required"]},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart = Cart.objects.get(user=user)
        if cart is None:
            cart = Cart.objects.create(user=user)

        cart_items = list(cart.items.all())
        if not cart_items:
            return Response(
                {"detail": "Your cart is empty."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            total_amount = 0.00
            order = Order.objects.create(
                user=user,
                shipping_address=str(shipping_address).strip(),
                email=email,
                status="PENDING"
            )

            order_items = []
            for item in cart_items:
                total = item.unit_price * item.quantity
                total_amount += total
                order_items.append(
                    OrderItem(
                        order=order,
                        product=item.product,
                        quantity=item.quantity,
                        unit_price=item.unit_price,
                    )
                )

            OrderItem.objects.bulk_create(order_items)
            order.total_amount = total_amount
            order.save(update_fields=["total_amount"])
            cart.items.all().delete()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class GenSignature(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        order = Order.objects.get(id=order_id)

        if order is None:
            return Response({"detail": "order not found"}, status=status.HTTP_404_NOT_FOUND)

        secret = settings.PAYMENT_SIGNATURE_SECRET
        payload = json.dumps({
            "event": "charge.success",
            "data": {
                "amount": float(order.total_amount),
                "currency": request.data.get("currency", "USD"),
                "metadata": { "order_id": order_id }
            }
        })

        signature = hmac.new(
            bytes(secret, "utf-8"),
            msg=bytes(payload, "utf-8"),
            digestmod=hashlib.sha256
        ).hexdigest()

        return Response({"X-Payment-Signature": signature}, status=status.HTTP_200_OK)


@csrf_exempt
def checkoutView(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    
    payment_signature = request.headers.get('X-Payment-Signature')
    if not payment_signature:
        return HttpResponse("You did not provide the payment_signature", status=401)

    try:
        payload = json.loads(request.body)
    except ValueError:
        return HttpResponse("Body is Empty", status=400)

    computed_signature = hmac.new(
        bytes(settings.PAYMENT_SIGNATURE_SECRET, "utf-8"),
        msg=bytes(json.dumps(payload), "utf-8"),
        digestmod=hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(computed_signature, payment_signature):
        return HttpResponse("Signatures do not match", status=401)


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
                    order.payment_reference = f"ORD-{order.id}-{payment_signature}"
                    order.save(update_fields=["status", "payment_reference"])
            except Order.DoesNotExist:
                print(f"webhook recieved for non-existent or processed ticket: {ticket_id}")

    return HttpResponse(status=200)


class OrderDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, order_id):
        order = Order.objects.get(id=order_id)
        if order is None:
            return Response(
                {"detail": "The order you are looking for does not exist"},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)
