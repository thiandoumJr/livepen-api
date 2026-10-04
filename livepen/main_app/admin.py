from django.contrib import admin
from main_app.models import (CustomAnonymousUser, Shot)

# Register your models here.
class CustomAnonymousUserAdmin(admin.ModelAdmin):
    pass


admin.site.register(CustomAnonymousUser, CustomAnonymousUserAdmin)
admin.site.register(Shot)
