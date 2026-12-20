from django.urls import path
from . import views


urlpatterns = [
    path("products/", views.ListProducts.as_view(), name="list_products"),
    path("products/<slug:slug>", views.GetProduct.as_view(), name="get_product"),
    path("review/", views.ReviewProduct.as_view(), name="review_product"),
]
