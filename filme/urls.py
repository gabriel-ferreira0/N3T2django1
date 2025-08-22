# filme/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.filmes_lista, name='filmes_lista'),
    path('novo/', views.filmes_criar, name='filmes_criar'),
    path('<int:pk>/', views.filmes_detalhes, name='filmes_detalhes'),
    path('<int:pk>/editar/', views.filmes_editar, name='filmes_editar'),
    path('<int:pk>/excluir/', views.filmes_excluir, name='filmes_excluir'),
]
