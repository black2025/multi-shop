from django.urls import path
from home.views import HomeView
from context_processors.context import SearchView

app_name = 'home'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('search/', SearchView.as_view(), name='search'),
]