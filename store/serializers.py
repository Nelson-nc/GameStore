from rest_framework import serializers
from .models import Product, Publisher, Genre, Developer


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "name", "slug", "get_products_count"]


class DeveloperSerializer(serializers.ModelSerializer):
    class Meta:
        model = Developer
        fields = ["id", "name", "slug", "get_products_count"]


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ["id", "name", "slug", "get_products_count"]


class ProductSerializer(serializers.ModelSerializer):
    genres = serializers.SlugRelatedField(
            many=True,
            slug_field="name",
            read_only=True
    )

    developers = serializers.SlugRelatedField(
            many=True,
            slug_field="name",
            read_only=True
    )

    publishers = serializers.SlugRelatedField(
            many=True,
            slug_field="name",
            read_only=True
    )

    class Meta:
        model = Product
        fields = ["id", "name", "slug", "price", "stock", "description", "genres", "developers", "publishers"]
