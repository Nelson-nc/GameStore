from django.urls import path
from . import views


urlpatterns = [
    path("", views.ShowCart.as_view(), name="show_cart"),
    path("clear/", views.ClearCart.as_view(), name="clear_cart"),
    path("items/", views.CreateCartItem.as_view(), name="create_cartitem"),
    path("items/<int:pk>", views.UpdateDeleteCartItem.as_view(), name="updatedelete_cartitem")
]
