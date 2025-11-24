from django.urls import path

from product.models import Product
from product.views import ProductDetailView, NavbarPartialView, ProductListView

app_name = 'product'
urlpatterns = [
    path('detail/<int:pk>', ProductDetailView.as_view(), name='detail'),
    path('navbar/', NavbarPartialView.as_view(), name='navbar'),
    path('products/', ProductListView.as_view(), name='list'),
]