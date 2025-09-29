from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Category, Author, Article
from .forms import CategoryForm, AuthorForm, ArticleForm

def get_headlines():
    return Article.objects.only("id", "title", "slug").order_by("-published_at")[:10]

def home(request):
    featured = Article.objects.filter(is_featured=True)[:5]
    latest = Article.objects.all()[:15]
    categories = Category.objects.all()
    return render(request, "home.html", {
        "featured": featured,
        "latest": latest,
        "categories": categories,
        "latest_headlines": get_headlines(),
    })

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    articles = category.articles.all()
    categories = Category.objects.all()
    return render(request, "category_detail.html", {
        "category": category,
        "articles": articles,
        "categories": categories,
        "latest_headlines": get_headlines(),
    })

def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    categories = Category.objects.all()
    return render(request, "article_detail.html", {
        "article": article,
        "categories": categories,
        "latest_headlines": get_headlines(),
    })

def search(request):
    q = request.GET.get("q","").strip()
    results = []
    if q:
        results = Article.objects.filter(
            Q(title__icontains=q) | 
            Q(summary__icontains=q) | 
            Q(content__icontains=q)
        )
    categories = Category.objects.all()
    return render(request, "search.html", {
        "q": q,
        "results": results,
        "categories": categories,
        "latest_headlines": get_headlines(),
    })

def custom_admin(request):
    # Handle Category Form
    if request.method == "POST" and "category_submit" in request.POST:
        c_form = CategoryForm(request.POST)
        if c_form.is_valid():
            c_form.save()
            return redirect("custom_admin")
    else:
        c_form = CategoryForm()

    # Handle Author Form
    if request.method == "POST" and "author_submit" in request.POST:
        a_form = AuthorForm(request.POST, request.FILES)
        if a_form.is_valid():
            a_form.save()
            return redirect("custom_admin")
    else:
        a_form = AuthorForm()

    # Handle Article Form
    if request.method == "POST" and "article_submit" in request.POST:
        art_form = ArticleForm(request.POST, request.FILES)
        if art_form.is_valid():
            art_form.save()
            return redirect("custom_admin")
    else:
        art_form = ArticleForm()

    context = {
        "category_form": c_form,
        "author_form": a_form,
        "article_form": art_form,
        "categories": Category.objects.all(),
        "authors": Author.objects.all(),
        "articles": Article.objects.all(),
        "latest_headlines": get_headlines(),
    }
    return render(request, "admin.html", context)


from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Author, Article
from .forms import CategoryForm, AuthorForm, ArticleForm

# Delete Article
def delete_article(request, id):
    art = get_object_or_404(Article, id=id)
    art.delete()
    return redirect("custom_admin")

# Edit Article
def edit_article(request, id):
    art = get_object_or_404(Article, id=id)
    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES, instance=art)
        if form.is_valid():
            form.save()
            return redirect("custom_admin")
    else:
        form = ArticleForm(instance=art)
    return render(request, "edit_article.html", {"form": form, "article": art})
