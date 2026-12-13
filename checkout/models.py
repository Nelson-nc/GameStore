from django.db import models
from django.conf import settings
import uuid


class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="orders", on_delete=models.PROTECT)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_reference = models.CharField(max_length=100, unique=True, blank=True, null=True)
    shipping_address = models.TextField()
    email = models.CharField(unique=True, blank=True, null=True)
    status = models.CharField(max_length=20, )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order - {self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey("store.Product", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Order ID - {self.order.id}"

