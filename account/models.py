import uuid
from importlib.metadata import requires

from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser


class UserManager(BaseUserManager):
    def  create_user(self, phone, email, password=None):
        """
        Creates and saves a User with the given email, date of
        birth and password.
        """
        if not phone:
            raise ValueError("Users must have an email address")

        user = self.model(
            phone=phone,
            email=self.normalize_email(email)
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone , email, password=None):
        """
        Creates and saves a superuser with the given email, date of
        birth and password.
        """
        user = self.create_user(
            phone,
            password=password,
            email=email
        )
        user.is_admin = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    email = models.EmailField(
        verbose_name="email address",
        null=True,
        blank=True,
        max_length=255,
        unique=True,
    )
    phone = models.CharField(max_length=20, unique=True)
    fullname = models.CharField(max_length=60)
    date_of_birth = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = ["email"]



    def __str__(self):
        return self.fullname

    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    @property
    def is_staff(self):
        "Is the user a member of staff?"
        # Simplest possible answer: All admins are staff
        return self.is_admin



class Otp(models.Model):
    token = models.UUIDField(default=uuid.uuid4, editable=False)
    phone = models.CharField(max_length=13)
    password = models.CharField(max_length=50)
    email = models.EmailField(blank=False, null=False)
    code = models.SmallIntegerField()
    expiration_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.phone



class UserAddress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    phone = models.CharField(max_length=13, blank=False, null=False)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(max_length=500)
    postal_code = models.CharField(max_length=10, blank=False, null=False)
    city = models.CharField(max_length=10, blank=False, null=False)

    def __str__(self):
        return self.user.fullname