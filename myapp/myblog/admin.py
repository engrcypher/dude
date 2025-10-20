from django.contrib import admin
from .models import Post

# Register your models here.
admin.site.site_header = "My Admin Blog"
admin.site.site_title = "My Blog Admin Portal"

admin.site.register(Post)