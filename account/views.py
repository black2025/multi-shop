from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect, reverse
from django.views import View
from account.forms import LoginForm, RegisterForm, CheckOtpForm, AddAddressForm
from django.contrib.auth import authenticate, login, logout
import ghasedakpack
from random import randint
from .models import Otp, User
import uuid, string, random
from django.db.models import Q

SMS = ghasedakpack.Ghasedak('2025')



class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, 'account/login_form.html', {'form': form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username= cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                return redirect('home:home')
            else:
                user_exist = User.objects.filter(Q(email=cd['username']) | Q(phone=cd['username'])).exists()
                if user_exist:
                    form.add_error('password', 'Your password is incorrect')
                else:
                    form.add_error('username', 'Your username is incorrect')
        return render(request, 'account/login_form.html', {'form': form})


def logoutView(request):
    logout(request)
    return redirect('home:home')

# using uuid4 for generating safe token instead of showing phone number in url.
unique_token = str(uuid.uuid4())


class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        return render(request, 'account/register_form.html', {'form': form})

    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            randcode = randint(1000, 9999)
            # SMS.verification({'receptor': cd["phone"], 'type': '1', 'template': 'template name', 'param1': 'randcode'})
            # you should use randcode value for param1 key. that will be send to user.
            Otp.objects.create(phone = cd['phone'], email= cd['email'], password = cd['password'] , code = randcode, token=unique_token)
            return redirect(reverse('account:check') + f'?token={unique_token}' + f'&code={randcode}')
        return render(request, 'account/register_form.html', {'form': form})

class OtpView(View):
    def get(self, request):
        form = CheckOtpForm()
        return render(request, 'account/otp_form.html', {'form': form})

    def post(self, request):
        form = CheckOtpForm(request.POST)
        code = request.GET.get('code')
        if form.is_valid():
            token = request.GET.get('token')
            cd = form.cleaned_data
            if Otp.objects.filter(code = cd['code'], token = token).exists():
                otp = Otp.objects.get(token = token)

                # here if you want that besides login form, user can also log in via a register form by token and code
                # you can use method get_or_create() to do that, and you should also assign another name just after
                # user variable like user, is_created = User.objects.get_or_created(....)
                user = User.objects.create_user(phone = otp.phone, email = otp.email, password= otp.password)
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
                otp.delete()
                return redirect('/')
        else:
            form.add_error('code', 'Invalid Code')

        return render(request, 'account/otp_form.html', {'form': form, 'code': code})


class AddAddressView(View):
    def get(self, request):
        form = AddAddressForm()
        return render(request, 'account/address_form.html', {'form': form})
    def post(self, request):
        form = AddAddressForm(request.POST)

        if form.is_valid():
            address = form.save(commit = False)
            address.user = request.user
            address.save()
            next_page = request.GET.get('next')
            if next_page:
                return redirect(next_page)

        return redirect('/')


class EditProfileView(View):
    def get(self, request):
        return render(request, 'account/Profile_form.html')

    def post(self, request):
        rp = request.POST
        # password = rp.get("password", "").strip()
        # password2 = rp.get("password2", "").strip()
        # if password != password2:
        #     raise ValidationError(
        #             'The two password fields didn\'t match.',
        #             code='incorrect_password'
        #             )

        request.user.fullname = rp.get('fullname')
        request.user.email = rp.get('email')
        request.user.phone = rp.get('phone')
        request.user.date_of_birth = rp.get('date_of_birth')
            # request.user.password = rp.get['password']
        request.user.save()
        return redirect('/')