from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

# this mixin do the login required for anonymous user to access
# pages that should user login first. you should also fix it in settings for login url

from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .cart_module import Cart
from product.models import Product
from .models import Order, OrderItem, DiscountCode


class CartDetailView(View):
    def get(self, request):
        cart = Cart(request)
        return render(request, 'cart/cart_detail.html', {'cart': cart})


class AddToCartView(View):
    def post(self, request, pk):
        product = get_object_or_404(Product, id=pk)
        size, color, quantity = request.POST.get('size', '-'), request.POST.get('color', '-'), request.POST.get('quantity')
        cart = Cart(request)
        cart.add(request=request, product=product, quantity=quantity, size=size, color=color)
        return redirect('cart:detail')


class DeleteFromCartView(View):
    def get(self, request, unique_id):
        cart = Cart(request)
        cart.remove(unique_id)
        return redirect('cart:detail')


class OrderDetailView(View):
    def get(self, request, pk):
        cart = Cart(request)
        order = get_object_or_404(Order, id=pk)
        return render(request, 'cart/order_detail.html', {'order': order, 'cart': cart})



class OrderCreateView(View):
    def get(self, request):
        cart = Cart(request)
        order = Order.objects.create(user=request.user, total_price=cart.total())
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                size=item['size'],
                color=item['color'],
                price=item['price'],
                quantity=item['quantity'])
        # cart.remove_cart()
        return redirect('cart:order_detail', order.id)



class ApplyDiscountView(View):
    def post(self, request, pk):
        order = get_object_or_404(Order, id=pk)
        code = request.POST.get('discount_code')
        discount_exist = get_object_or_404(DiscountCode, code=code)
        if discount_exist.quantity == 0:
            print('no discount')
        order.total_price -= (order.total_price * discount_exist.percent) / 100
        order.save()
        discount_exist.quantity -= 1
        discount_exist.save()
        return redirect('cart:order_detail', order.id)


# @require_POST
# def add_to_cart_view_name(request):
#cart:order_detail , order.id        # 1. Process the form data (size, color, quantity) from request.POST
#         # ... logic to add product to cart ...
#
#         # 2. Return a success JSON response (HTTP 200)
#         return JsonResponse({
#             'status': 'success',
#             'message': 'Product added successfully!'
#         })
#
#     except Exception as e:
#         # 3. Return an error JSON response (HTTP 400/500 if an issue occurred)
#         return JsonResponse({
#             'status': 'error',
#             'message': str(e)
#         }, status=400)