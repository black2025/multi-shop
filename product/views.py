from django.shortcuts import render
from django.views.generic import DetailView, TemplateView, ListView
from product.models import Product, Category, Color


class ProductDetailView(DetailView):
    model = Product
    context_object_name = 'product'
    queryset = Product.objects.all()

class NavbarPartialView(TemplateView):
    template_name = 'include/nav bar.html'
    def get_context_data(self, **kwargs):
        context = super(NavbarPartialView, self).get_context_data()
        context['category'] = Category.objects.all()
        return context


# class ProductListView(ListView):
#     model = Product
#     product_list = Product.objects.all()
#     def total_price(self):
#         for product in self.product_list:
#             total = product.price - (product.price / product.discount)
#             return total
#     context_object_name = 'products'
#     def context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['total'] = total_price
#
#
# from django.views.generic import ListView
# from .models import Product  # Assuming 'Product' is in the same app or directory


class ProductListView(ListView):
    model = Product
    paginate_by = 6
    context_object_name = 'products'

    def get_context_data(self, **kwargs):
        request = self.request
        # colors = request.GET.getlist('color')

        low_price = request.GET.get('low_price')
        high_price = request.GET.get('high_price')
        queryset = Product.objects.filter(price__range=(low_price, high_price)).distinct() # distinct avoid repetition
        context = super(ProductListView, self).get_context_data()
        context['filter'] = queryset
        return context