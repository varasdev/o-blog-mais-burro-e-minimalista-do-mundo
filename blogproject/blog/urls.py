from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_posts, name='lista_posts'),
    path('criar/', views.criar_post, name='criar_post'),
    path('editar/<int:pk>/', views.editar_post, name='editar_post'),
    path('excluir/<int:pk>/', views.excluir_post, name='excluir_post'),
]
