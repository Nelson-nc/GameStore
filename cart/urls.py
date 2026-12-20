from django.urls import path
from . import views


urlpatterns = [
    path("", views.ShowCart.as_view(), name="show_cart"),
    path("items/clear/", views.ClearCart.as_view(), name="clear_cart"),
    path("items/create/", views.CreateCartItem.as_view(), name="create_cartitem"),
    path("items/update/<int:pk>", views.UpdateDeleteCartItem.as_view(), name="updatedelete_cartitem")
]
