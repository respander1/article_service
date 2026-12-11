from django.urls import path

from . import api, views

urlpatterns = [
    path('articles/', views.article_list, name='article_list'),
    path('articles/create/', views.article_create, name='article_create'),
    path('articles/<int:pk>/edit/', views.article_edit, name='article_edit'),
    path('articles/<int:pk>/delete/', views.article_delete, name='article_delete'),
    path('api/articles/', api.articles_collection, name='api_articles'),
    path('api/articles/<int:pk>/', api.article_detail, name='api_article_detail'),
]
