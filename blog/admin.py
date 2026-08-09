from django.contrib import admin
from .models import Post,Comment,Category
# Register your models here.
# admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Category)


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    list_filter = ('author', 'created_at','category')
    search_fields = ('title', 'content')

admin.site.register(Post, PostAdmin)


# class CommentAdmin(admin.ModelAdmin):
#     list_display = ('post', 'user', 'created_at')
#     list_filter = ('post', 'created_at')
#     search_fields = ('content',)

# admin.site.register(Comment, CommentAdmin)

# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('name',)
#     search_fields = ('name',)

# admin.site.register(Category, CategoryAdmin)