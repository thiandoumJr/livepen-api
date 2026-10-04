from django.db import models
from django.contrib.auth.models import (AbstractUser, AbstractBaseUser, PermissionsMixin
                                        , BaseUserManager)


class MyCustomAnonymousUserManager(BaseUserManager):
    def create_user(self, anonymous_key, **extra_fields):
        if not anonymous_key:
            raise ValueError('The anonymous_key field must be set')
        
        # Normalize/clean the anonymous_key if necessary
        user = self.model(anonymous_key=anonymous_key, **extra_fields)

        if ('is_superuser' in extra_fields) and (extra_fields['is_superuser'] == True):
            user.set_password(extra_fields['password'])
        else:
            # This explicitly tells Django there is no password for this user
            user.set_unusable_password()
     
        user.save(using=self._db)
        return user

    def create_superuser(self, anonymous_key, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        return self.create_user(anonymous_key, **extra_fields)

    
class CustomAnonymousUser(AbstractBaseUser, PermissionsMixin):
    anonymous_key = models.CharField(max_length=255, unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

    objects = MyCustomAnonymousUserManager()

    USERNAME_FIELD = 'anonymous_key'
    REQUIRED_FIELDS = ['password'] #required for admin superuser creation

    password = models.CharField(max_length=250, blank=False, null=True)
    #password = None

    def __str__(self):
        return f"User-{self.anonymous_key[:8]}..."



class Shot(models.Model):
    url_image = models.ImageField(upload_to='shots', blank=False, null=False) # need configs
    date_shot = models.DateTimeField(blank=False, null=False)
    index_shot = models.IntegerField(blank=False, null=False)
    # Session having no own model yet
    session_timestamp = models.CharField(max_length=255, blank=False, null=False)
    user = models.ForeignKey(CustomAnonymousUser, on_delete = models.CASCADE
                             , blank=False, null=False, related_name='shots')
    discovered = models.BooleanField(default=False, null=False, blank=True)

    def __str__(self):
        return str(self.id)


class Location(models.Model):
    flag = models.ImageField(upload_to='flags', blank=True, null=True)
    name = models.CharField(max_length=255, blank=False, null=False)
    indicator = models.CharField(max_length=7, blank=False, null=False)
    parent_location = models.ForeignKey('self',
        on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        val = ""
        val = val + self.name
        if (self.indicator):
            val = val + "-" + self.indicator
        return val


class ProfileCompletion(models.Model):
    email = models.EmailField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, blank=True, null=True)
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)