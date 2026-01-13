from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# Импортируем views напрямую
from school.views import student_list
from articles.views import article_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('school/', student_list, name='student_list'),
    path('articles/', article_list, name='article_list'),
    path('', article_list, name='home'),  # главная страница
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)