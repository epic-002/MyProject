from django.contrib import admin

# Register your models here.
from . models import *
admin.site.register(user)
admin.site.register(driver)
admin.site.register(complaint)
admin.site.register(ibike)
admin.site.register(icart)
admin.site.register(admino)
admin.site.register(hist)
admin.site.register(taxi)
admin.site.register(Feedbacks)

