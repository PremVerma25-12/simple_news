from django.contrib import admin
from django.urls import path
from news import views as news_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', news_views.home, name='home'),
    path('category/<slug:slug>/', news_views.category_detail, name='category_detail'),
    path('article/<slug:slug>/', news_views.article_detail, name='article_detail'),
    path('search/', news_views.search, name='search'),
    path("admin-panel/", news_views.custom_admin, name="custom_admin"),
    path("article/<int:id>/delete/", news_views.delete_article, name="delete_article"),
    path("article/<int:id>/edit/", news_views.edit_article, name="edit_article"),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
