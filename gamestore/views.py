from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


routes = {
    "Description": {
        "Method": ["URL", "format"]
    },
    "list Product, Genres, etc.": {
        "GET": ["/api/products/"]
    },
    "product detail": {
        "GET": ["/api/products/<slug>"]
    },
    "rate and review a product": {
        "POST": [
            "/api/review/",
            {
                "comment": "",
                "rating": 0.0,
                "product_id": 0
            }
        ]
    },
    "get user cart": {
        "GET": ["/api/cart/", "requires auth"]
    },
    "clear cart": {
        "POST": ["/api/cart/items/clear"]
    },
    "add to cart": {
        "POST": [
            "/api/cart/items/create",
            {
                "product": 0,
                "quantity": 0
            }
        ]
    },
    "update cart": {
        "PUT/DELETE": [
            "/api/cart/items/update/<product_id>",
            {
                "quantity": 0
            }
        ]
    },
    "register user": {
        "POST": [
            "/api/auth/register",
            {
                "username": "",
                "first_name": "",
                "last_name": "",
                "email": "",
                "password": ""
            }
        ]
    },
    "generate JWT token": {
        "POST": [
            "/api/auth/token",
            {
                "username": "",
                "password": ""
            }
        ]
    },
    "refresh JWT token": {
        "POST": [
            "/api/auth/token/refresh",
            {
                "refresh": ""
            }
        ]
    },
    "user profile": {
        "GET": ["/api/profile", "requires auth"]
    },
    "proceed to checkout": {
        "POST": [
            "/api/order",
            {
                "email": "",
                "shipping_address": ""
            }
        ]
    },
    "generate payment signature": {
        "POST": ["/api/order/get_signature/<order_id>"]
    },
    "order details": {
        "GET": ["api/order/details/<order_id>"]
    },
    "checkout": {
        "POST": [
            "api/checkout/",
            "still in testing",
            "X-Payment-Signature header required and auth",
            {
                "event": "",
                "data": {
                    "amount": 0,
                    "currency": "",
                    "metadata": {
                        "order_id": 0
                    }
                }
            }
        ]
    }
}

class HomeView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(routes, status=status.HTTP_200_OK)
