from django.contrib import admin
from .models import Category, Author, Article

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]
    list_display = ["name", "slug"]

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name", "twitter"]
    search_fields = ["name", "bio"]

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "author", "is_featured", "published_at"]
    list_filter = ["category", "is_featured", "published_at"]
    search_fields = ["title", "summary", "content"]
    autocomplete_fields = ["category", "author"]
    fieldsets = (
        ("Basics", { "fields": ("title", "slug", "summary", "content", "cover_image") }),
        ("Meta", { "fields": ("category", "author", "is_featured", "tags") }),
    )
    prepopulated_fields = {"slug": ("title",)}
    class Media:
        css = { "all": ("admin/custom_admin.css",) }
