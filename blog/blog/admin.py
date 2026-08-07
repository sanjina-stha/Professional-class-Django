from django.contrib import admin
from .models import post, Category, Comment

# Register your models here.
admin.site.site_header = "Blog CMS Administration"
admin.site.site_title = "Blog CMS Admin Portal"
admin.site.index_title = "Welcome to the Blog CMS Admin Portal"
admin.site.register(post)
admin.site.register(Category)
admin.site.register(Comment)



