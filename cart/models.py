from django.core.validators import EmailValidator
from django.db import models
from account.models import User
from product.models import Size, Color, Product


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)


    def __str__(self):
        return self.user.fullname



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items_order')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='items_product')
    size = models.CharField(max_length=10, null=True, blank=True)
    color = models.CharField(max_length=20)
    quantity = models.SmallIntegerField(default=1)
    price = models.FloatField()


class DiscountCode(models.Model):
    code = models.CharField(max_length=12)
    percent = models.SmallIntegerField(default=0)
    quantity = models.SmallIntegerField(default=1)
    expires = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
