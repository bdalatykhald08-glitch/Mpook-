from django.contrib import admin
from django.contrib.auth.models import User
from .models import  Profile, Tag, Query, Blog, Article

# Register your models here.

admin.site.register(Profile)
admin.site.register(Tag)
admin.site.register(Query)
admin.site.register(Blog)
admin.site.register(Article)





