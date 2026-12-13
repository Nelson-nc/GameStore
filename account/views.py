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
        if User.objects.filter(username=request.data.get("username")):
            return Response("Username is already taken", status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=request.data.get("email")):
            return Response("User with that email already exists", status=status.HTTP_400_BAD_REQUEST)

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=request.data.get("username"),
                    first_name=request.data.get("first_name"),
                    last_name=request.data.get("last_name"),
                    email=request.data.get("email"),
                    password=request.data.get("password")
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

