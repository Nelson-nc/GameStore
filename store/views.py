from decimal import Decimal
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from .models import Product, Publisher, Genre, Developer, Review
from .serializers import ProductSerializer, PublisherSerializer, DeveloperSerializer, GenreSerializer, ReviewSerializer


class ListProducts(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        products = Product.objects.filter(stock__gt=0, **request.query_params.dict())
        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class GetProduct(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        product = Product.objects.get(slug=slug)

        if product is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ListGenres(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        genres = Genre.objects.all()
        serializer = GenreSerializer(genres, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class ListDevelopers(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        developers = Developer.objects.all()
        serializer = DeveloperSerializer(developers, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class ListPublishers(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        publishers = Publisher.objects.all()
        serializer = PublisherSerializer(publishers, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class ReviewProduct(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        comment = request.data.get("comment", None)
        rating = request.data.get("rating", None)
        product_id = request.data.get("product", None)

        if comment is None and rating is None and product_id is None:
            return Response(status=status.HTTP_400_BAD_REQUEST)

        product = Product.objects.get(id=product_id) 
        if product is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        review = Review.objects.create(user=user, product=product, comment=comment, rating=Decimal(rating))
        review.full_clean()
        review.save()

        serializer = ReviewSerializer(review)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
