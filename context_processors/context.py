from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from django.views import View
from cart.cart_module import Cart
from cart.models import Order
from product.models import Product


class SearchView(View):
    def get(self, request):
        query = request.GET.get('q')
        result = Product.objects.filter(name__icontains=query)
        page = request.GET.get('page')
        paginator = Paginator(result, 4)
        product_list = paginator.get_page(page)
        return render(request, 'home/shoplist.html', {'product_list': product_list})


def navorder(request):
    cart = Cart(request)
    latest_order = None

    if request.user.is_authenticated:
        latest_order = Order.objects.filter(user=request.user).last()

    return {'nav_order': latest_order}
