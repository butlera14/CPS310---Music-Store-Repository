from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),
    path('customers/new', views.create_customer, name='create_customer'),
    path('repairs/', views.repair_list, name='repair_list'),
    path('repairs/new', views.create_repair, name='create_repair'),
    path('products/', views.product_list, name='product_list')
]
