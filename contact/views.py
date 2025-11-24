from django.shortcuts import render, redirect
from django.views import View

from contact.forms import ContactForm
from contact.models import Contact


class ContactView(View):
    def get(self,request):
        form = ContactForm()
        return render(request, 'contact/contact_form.html', {'form':form})


    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            name = cd['name']
            email = cd['email']
            subject = cd['subject']
            message = cd['message']
            Contact.objects.create(name=name, email=email, subject=subject, message=message)
            return redirect('/')
        return render(request, 'contact/contact_form.html', {'form': form})


def resume(request):
    return render(request, 'contact/resume.html')