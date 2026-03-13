from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),             # http://localhost:8000/
    path('create/', views.create, name='create'),  # http://localhost:8000/create/
    path('edit/', views.edit, name='edit'),        # http://localhost:8000/edit/
    path('article/', views.article, name='article'), # http://localhost:8000/article/
]