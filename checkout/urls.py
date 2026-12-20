from django.urls import path
from . import views


urlpatterns = [
    path("order/", views.PlaceOrder.as_view(), name="place_order"),
    path("order/get_signature/<str:order_id>", views.GenSignature.as_view(), name="gen_signature"),
    path("order/details/<str:order_id>", views.OrderDetailView.as_view(), name="order_detail"),
    path("checkout/", views.checkoutView, name="checkout"),
    # path("cancle/<str:order_id>", -, name="cancle-order"),
]
