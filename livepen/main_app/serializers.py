from .models import (CustomAnonymousUser)
from rest_framework import serializers

class CustomAnonymousUserSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = CustomAnonymousUser

