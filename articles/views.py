from django.shortcuts import render
from .models import Article

def article_list(request):
    articles = Article.objects.prefetch_related('scopes__tag').all()
    return render(request, 'articles/article_list.html', {'articles': articles})