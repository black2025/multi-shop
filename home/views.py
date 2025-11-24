from django.shortcuts import render
from django.views.generic import TemplateView
from product.models import Category, Product


# from time import sleep


class HomeView(TemplateView):
    template_name = 'home/index.html'
    # sleep(10)
    # sleep for the first time will cause reloading time makes long for 10 seconds
    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        context['categories'] = Category.objects.all()
        context['products'] = Product.objects.all()
        return context
