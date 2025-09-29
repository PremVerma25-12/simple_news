from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from news.models import Category, Author, Article

class Command(BaseCommand):
    help = "Seed demo data (categories, author, articles) and create superuser if missing"
    def handle(self, *args, **kwargs):
        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "admin123")
            self.stdout.write(self.style.SUCCESS("Created admin user (admin/admin123)"))
        cats = ["India", "World", "Business", "Sports", "Tech", "Entertainment"]
        for c in cats:
            Category.objects.get_or_create(name=c)
        author, _ = Author.objects.get_or_create(name="Staff Reporter", defaults={"bio":"Demo author"})
        india = Category.objects.get(name="India")
        for i in range(1, 6):
            Article.objects.get_or_create(
                title=f"Sample Headline {i}",
                defaults=dict(
                    summary="This is a sample summary for the article.",
                    content="This is placeholder content for your academic demo project.",
                    category=india,
                    author=author,
                    is_featured=True,
                )
            )
        self.stdout.write(self.style.SUCCESS("Seeded demo content"))
