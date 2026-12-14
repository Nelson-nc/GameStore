from django.urls import path
from . import views


urlpatterns = [
    path("", views.PlaceOrder.as_view(), name="place_order"),
    path("gen_signature/<str:order_id>", views.GenSignature.as_view(), name="gen_signature"),
    path("checkout/", views.checkoutView, name="checkout"),
]
