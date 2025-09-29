# news/forms.py
from django import forms
from .models import Category, Author, Article

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'bio', 'twitter', 'avatar']

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'summary', 'content', 'cover_image', 'category', 'author', 'is_featured', 'tags']
