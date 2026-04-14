from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_transaction, name='create_transaction'),
    path('analytics/', views.analytics, name='analytics'),
path('products/', views.product_list, name='product_list'),
path('products/add/', views.add_product, name='add_product'),
path('products/delete/<int:id>/', views.delete_product, name='delete_product'),
]