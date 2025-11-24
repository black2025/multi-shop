from django.urls import path
from cart.views import CartDetailView, AddToCartView, DeleteFromCartView, OrderDetailView, OrderCreateView, \
    ApplyDiscountView

app_name = 'cart'
urlpatterns = [
    path('cart/', CartDetailView.as_view(), name='detail'),
    path('addcart/<int:pk>', AddToCartView.as_view(), name='add'),
    path('delete/<str:unique_id>', DeleteFromCartView.as_view(), name='delete'),
    path('order/<int:pk>', OrderDetailView.as_view(), name='order_detail'),
    path('order/add', OrderCreateView.as_view(), name='order_add'),
    path('discount/<int:pk>', ApplyDiscountView.as_view(), name='discount_add'),
]