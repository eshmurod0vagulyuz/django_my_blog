from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('posts/', views.posts_view, name='posts'),
    path('posts/<int:id>/', views.detail, name='detail'),
]
