from django.contrib import admin

# Register your models here.
from .models import Register,Events

admin.site.register(Register)
admin.site.register(Events)