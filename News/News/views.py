from django.shortcuts import render, get_object_or_404
from .models import Category, News

def home(request):
    categories = Category.objects.all()
    return render(request, "home.html", {"categories": categories})


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    news_list = category.news.all()
    return render(request, "category.html", {"category": category, "news_list": news_list})


def news_detail(request, slug):
    news_item = get_object_or_404(News, slug=slug)
    return render(request, "news_detail.html", {"news": news_item})
