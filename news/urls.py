from django.urls import path
from . import views

app_name = 'news'
urlpatterns = [
    path('', views.articles, name='articles'),
    path('<int:article_id>/', views.articles_detail, name='articles_detail')
]