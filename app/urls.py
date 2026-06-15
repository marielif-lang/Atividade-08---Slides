from django.urls import path
from . import views

urlpatterns = [
    path('', views.minha_view, name='home'),
    path('produtos/', views.produtos_view,  name='produtos'),
    path('produtos/list/', views.produtos2_view,  name='produtos'),
    path('vitrine/', views.vitrine,  name='vitrine'),
    path('produtos/<int:produto_id>/', 
         views.produto_detalhe_view, name='produto_detalhe'),
    path('sobre/', views.sobre_nos, name='sobre'),
    path('vitrines/', views.vitrines, name='vitrines'),
]