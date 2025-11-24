from django.urls import path

from contact.views import ContactView, resume

app_name = 'contact'
urlpatterns = [
    path('contact/', ContactView.as_view(), name='contact'),
    path('resume/', resume, name='resume'),
]