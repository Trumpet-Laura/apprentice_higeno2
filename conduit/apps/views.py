from django.shortcuts import render, redirect
from .models import Article

def home(request):
    articles = Article.objects.all().order_by("created_at")
    return render(request, "apps/home.html", {"articles": articles})

# Create画面を表示する関数
def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        subtitle = request.POST.get("subtitle")
        body = request.POST.get("body")
        tag = request.POST.get("tag")

        Article.objects.create(
            title=title,
            subtitle=subtitle,
            body=body,
            tag=tag
        )

        return redirect("/")

    return render(request, "apps/Create.html")

# Edit画面を表示する関数
def edit(request):
    return render(request, 'apps/Edit.html')

# Article画面を表示する関数
def article(request):
    return render(request, 'apps/Article.html')
# Create your views here.
