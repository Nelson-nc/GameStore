from django.db import models
from decimal import Decimal
from django.core.validators import MaxValueValidator, MinValueValidator
from django.conf import settings


class Publisher(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)

    def __str__(self):
        return self.name

    def get_products_count(self):
        count = 0
        count += len(self.products.all())
        return count


class Developer(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)

    def __str__(self):
        return self.name

    def get_products_count(self):
        count = 0
        count += len(self.products.all())
        return count


class Genre(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)

    def __str__(self):
        return self.name

    def get_products_count(self):
        count = 0
        count += len(self.products.all())
        return count


class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=1)
    description = models.TextField()
    genres = models.ManyToManyField(Genre, related_name="products")
    developers = models.ManyToManyField(Developer, related_name="products")
    publishers = models.ManyToManyField(Publisher, related_name="products")

    def __str__(self):
        return self.name


class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviews")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    comment = models.TextField()
    rating = models.DecimalField(max_digits=2, decimal_places=1, validators=[
        MinValueValidator(Decimal('0.0')),
        MaxValueValidator(Decimal('5.0'))
    ])

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(rating__gte=Decimal('0.0')) & models.Q(rating__lte=Decimal('5.0')),
                name='rating_range_0_to_5'
            )
        ]
