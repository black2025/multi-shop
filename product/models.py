from datetime import datetime

from django.db import models


class Size(models.Model):
    size = models.CharField(max_length=10)

    def __str__(self):
        return self.size

class Color(models.Model):
    color = models.CharField(max_length=20)

    def __str__(self):
        return self.color

class Category(models.Model):
    category = models.CharField(max_length=20)
    slug = models.SlugField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, related_name='children', blank=True, null=True)
    def __str__(self):
        return self.category

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField(blank=True, null=True)
    category = models.ManyToManyField(Category, related_name='category_products')
    description = models.TextField()
    discount = models.FloatField(blank=True, null=True)
    image = models.ImageField(upload_to="images/product/", null=True, blank=True, default='images/product/screenshot_181931.png')
    size = models.ManyToManyField(Size, related_name='size_model', blank=True)
    color = models.ManyToManyField(Color, related_name='color_model')
    def __str__(self):
        return self.name

    def discount_price(self):
        if self.discount:
            discounted = self.price - (self.price * self.discount / 100)
            return discounted

class Information(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='information_product', null=True)
    speciality = models.CharField(max_length=500)
    def __str__(self):
        return self.speciality