from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db.models.fields import IntegerField

from .models import User, UserAddress


class UserCreationForm(forms.ModelForm):
    """A form for creating new users. Includes all the required
    fields, plus a repeated password."""

    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(
        label="Password confirmation", widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ["phone"]

    def clean_password2(self):
        # Check that the two password entries match
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        # Save the provided password in hashed format
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class UserChangeForm(forms.ModelForm):
    """A form for updating users. Includes all the fields on
    the user, but replaces the password field with admin's
    disabled password hash display field.
    """

    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = ["phone", "password", "email", "date_of_birth", "is_active", "is_admin"]



# def start_with_0(value):
#     if value[0:2] != '09':
#         raise forms.ValidationError('Phone number must be started by 09')

# this also another way to make custom validators and easily add it to phone field like: validators=[start_with_0]
# also  you must type validators = [start_with_0] in LoginForm class as a field.


class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={'class': "form-control", 'placeholder': 'Your Phone or Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': "form-control", 'placeholder': 'Your Password'}))
    #validators = [start_with_0]
    # you can also use validators=[validators.validate_email] for example, in the option above without writing clean function. im not using it because of choices in
    # that way are limited, but if your condition matches to those methods, it's better to use them.
    def clean_username(self):
        username = self.cleaned_data.get("username", "").strip()  # Get username, default to "", and strip() remove whitespace at first and end of string.
        # 1. Normalize the number to the standard '09' format
        if username.isdigit():
            if username.startswith('+989'):
                username = username.replace('+989', '09', 1)  # Replace only the first occurrence
            elif username.startswith('0989'):
                username = username.replace('0989', '09', 1)

        # 2. Validate the normalized number
            elif not username.startswith('09'):
                self.add_error('username', 'Invalid phone number format. Please use 09, +989, or 0989.')
            elif len(username) != 11:
                self.add_error('username', 'Phone Number must be exactly 11 digits (starting with 09).')
            return username
        try:
            validate_email(username)
            return username
        except ValidationError:
            raise ValidationError('Invalid Email. It should be like test@test.com')

class RegisterForm(forms.Form):
    phone = forms.CharField(max_length=13, required=True, widget=forms.TextInput(attrs={'class': "form-control", 'placeholder': 'Your Phone'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': "form-control", 'placeholder': 'Your Email'}))
    password = forms.CharField(max_length=50, required=True, widget=forms.PasswordInput(attrs={'class': "form-control", 'placeholder': 'Your Password'}))
    password2 = forms.CharField(max_length=50, required=True, widget=forms.PasswordInput(attrs={'class': "form-control", 'placeholder': 'Repeat Your Password'}))

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()

        if phone.startswith('+989'):
            phone = phone.replace('+989', '09', 1)
        elif phone.startswith('0989'):
            phone = phone.replace('0989', '09', 1)

        if not phone.startswith('09'):
            self.add_error('phone', 'Invalid phone number format. Please use 09, +989, or 0989.')
        if not phone.isdigit():
            self.add_error('phone', f'You must enter a number instead of {phone}.')
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password", "").strip()
        password2 = cleaned_data.get("password2", "").strip()
        if password != password2:
            raise ValidationError(
                'The two password fields didn\'t match.',
                code='incorrect_password'
            )
        return cleaned_data


class CheckOtpForm(forms.Form):
    code = forms.CharField(max_length=4, required=True, widget=forms.NumberInput(attrs={
        'class': 'form-control',
        'type': 'number',
        'placeholder': 'Enter the verification code above',
    }))



class AddAddressForm(forms.ModelForm):
    user = forms.IntegerField(required=False)
    class Meta:
        model = UserAddress
        fields = ['phone', 'email', 'postal_code', 'city', 'address', 'user']


