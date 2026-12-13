from django.db import models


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
