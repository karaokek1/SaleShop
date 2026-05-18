from django.urls import path
from . import views

urlpatterns = [

    path('customers/', views.customers, name='customers'),
    path('customers/add/', views.add_customer),
    path('customers/edit/<int:id>/', views.edit_customer),
    path('customers/delete/<int:id>/', views.delete_customer),

    path('sellers/', views.sellers, name='sellers'),
    path('products/', views.products, name='products'),
    path('sales/', views.sales, name='sales'),

]