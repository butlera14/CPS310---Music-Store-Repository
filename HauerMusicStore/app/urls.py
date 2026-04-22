from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),
    path('customers/new', views.create_customer, name='create_customer'),
    path('repairs/', views.repair_list, name='repair_list'),
    path('repairs/new', views.create_repair, name='create_repair'),
    path('products/', views.product_list, name='product_list'),
    path('employees/new', views.create_employee, name='create_employee'),
    path('employees/<int:id>', views.view_employee, name='view_employee'),
    path('employees/edit/<int:id>', views.edit_employee, name='edit_employee'),
    path('employees/new-instructor', views.create_instructor, name='create_instructor'),
    path('employees/new-cashier', views.create_cashier, name='create_cashier'),
    path('employees/new-restocker', views.create_restocker, name='create_restocker'),
    path('employees/new-technician', views.create_technician, name='create_technician'),
    path('manage-products', views.manage_products, name='manage_products'),
    path('manage-products/suppliers', views.supplier_list, name='supplier_list'),
    path('manage-products/new', views.create_product, name='create_product'),
    path('manage-products/suppliers/new', views.create_supplier, name='create_supplier'),
    path('manage-products/<int:id>', views.view_product, name='view_product'),
    path('manage-products/new-restock-order', views.create_restock_order, name='create_restock_order'),
    path('manage-products/restock-orders', views.restock_order_list, name='restock_order_list'),
]
