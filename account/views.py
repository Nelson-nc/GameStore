from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import get_user_model
from .serializers import UserSerializer
from django.db import transaction
from cart.models import Cart


User = get_user_model()

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username", None)
        first_name = request.data.get("first_name", None)
        last_name = request.data.get("last_name", None)
        email = request.data.get("email", None)
        password = request.data.get("password", None)

        if username is None or first_name is None or last_name is None or email is None or password is None:
            return Response({"detail": "Please provide a valid body"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username):
            return Response({"detail": "Username is already taken"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email):
            return Response({"detail": "User with that email already exists"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                        username=username, first_name=first_name, last_name=last_name, email=email, password=password
                )

                Cart.objects.create(user=user)
                serializer = UserSerializer(user)

                return Response(serializer.data, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response(e, status=status.HTTP_400_BAD_REQUEST)



class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = User.objects.get(id=self.request.user.id)

        if user is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

