from account.views import LoginView, RegisterView, OtpView, logoutView, AddAddressView, EditProfileView
from django.urls import path


app_name = 'account'

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', logoutView, name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('check/', OtpView.as_view(), name='check'),
    path('address/', AddAddressView.as_view(), name='address'),
    path('profile/', EditProfileView.as_view(), name='profile'),
]