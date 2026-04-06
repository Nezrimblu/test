from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('news/', views.news, name='news'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
    path('catalog/', views.catalog, name='catalog'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('search/', views.search, name='search'),
    # Админка для товаров
    path('myadmin/', views.myadmin, name='myadmin'),
    path('myadmin/product/add/', views.product_add, name='product_add'),
    path('myadmin/product/edit/<int:product_id>/', views.product_edit, name='product_edit'),
    path('myadmin/product/delete/<int:product_id>/', views.product_delete, name='product_delete'),
]