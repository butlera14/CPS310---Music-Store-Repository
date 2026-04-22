from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *

# Create your views here.
def restock_order_list(request):
    orders = RestockOrder.objects.all().order_by("date")
    return render(request, "restock_orders.html", {"orders": orders})

def create_restock_order(request):
    if request.method == "POST":
        form = RestockOrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('')
    else:
        form = RestockOrderForm()
    return render(request, 'create_restock_order.html', {"form": form})

def view_product(request, id):
    product = get_object_or_404(Product, product_id=id)
    return render(request, "view_product.html", {
        "product": product, 
        })

def manage_products(request):
    products = Product.objects.all()
    return render(request, 'manage_products.html', {'products': products})

def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'manage_suppliers.html', {'suppliers': suppliers})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return redirect('/manage-products/' + str(product.product_id), product_id=id)
    else:
        form = ProductForm()
    return render(request, 'create_product.html', {"form": form})

def create_supplier(request):
    if request.method == "POST":
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/manage-products/suppliers')
    else:
        form = SupplierForm()
    return render(request, 'create_supplier.html', {"form": form})

def employee_list(request):
    filter = request.GET.get("filter")
    match filter:
        case 'instructor':
            employees = Employee.objects.filter(instructor__isnull=False)
        case 'restocker':
            employees = Employee.objects.filter(restocker__isnull=False)
        case 'cashier':
            employees = Employee.objects.filter(cashier__isnull=False)
        case 'technician':
            employees = Employee.objects.filter(technician__isnull=False)
        case _:
            employees = Employee.objects.all()
    return render(request, 'employees.html', {'employees': employees})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.hmtl', {'products': products})

def create_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/customers/new")
    else:
        form = CustomerForm()

    return render(request, "create_customer.html", {"form": form})

def repair_list(request):
    repairs = Repair.objects.all().filter(status='active').order_by('date')
    return render(request, "view_repairs.html", {'repairs': repairs})

def create_repair(request):
    if request.method == "POST":
        form = RepairForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/repairs/new")
    else:
        form = RepairForm()

    return render(request, "create_repair.html", {"form": form})

def create_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save()
            return redirect("/employees/" + str(employee.employee_id), employee_id=id)
    else:
        form = EmployeeForm()

    return render(request, "create_employee.html", {"form": form})

def view_employee(request, id):
    employee = get_object_or_404(Employee, employee_id=id)
    instructor = getattr(employee, "instructor", None)
    cashier = getattr(employee, "cashier", None)
    restocker = getattr(employee, "restocker", None)
    technician = getattr(employee, "technician", None)
    return render(request, "view_employee.html", {
        "employee": employee, 
        "instructor": instructor,
        "technician": technician, 
        "cashier": cashier,
        "restocker": restocker
        })

def edit_employee(request, id):
    employee = get_object_or_404(Employee, employee_id=id)
    instructor = getattr(employee, "instructor", None)
    cashier = getattr(employee, "cashier", None)
    restocker = getattr(employee, "restocker", None)
    technician = getattr(employee, "technician", None)

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee, prefix="employee")
        instructor_form = InstructorForm(request.POST, instance=instructor, prefix="instructor") if instructor else None
        cashier_form = CashierForm(request.POST, instance=cashier, prefix="cashier") if cashier else None
        restocker_form = RestockerForm(request.POST, instance=restocker, prefix="restocker") if restocker else None
        technician_form = TechnicianForm(request.POST, instance=technician, prefix="technician") if technician else None
        if form.is_valid():
            employee = form.save()
            if instructor_form and instructor_form.is_valid():
                instructor_obj = instructor_form.save(commit=False)
                instructor_obj.employee = employee
                instructor_obj.save()
            
            if cashier_form and cashier_form.is_valid():
                cashier_obj = cashier_form.save(commit=False)
                cashier_obj.employee = employee
                cashier_obj.save()

            if restocker_form and restocker_form.is_valid():
                restocker_obj = restocker_form.save(commit=False)
                restocker_obj.employee = employee
                restocker_obj.save()

            if technician_form and technician_form.is_valid():
                technician_obj = technician_form.save(commit=False)
                technician_obj.employee = employee
                technician_obj.save()
            
            return redirect("/employees/" + str(employee.employee_id), employee_id=id)
    else:
        form = EmployeeForm(instance=employee, prefix="employee")
        instructor_form = InstructorForm(instance=instructor, prefix="instructor")
        cashier_form = CashierForm(instance=cashier, prefix="cashier")
        restocker_form = RestockerForm(instance=restocker, prefix="restocker")
        technician_form = TechnicianForm(instance=technician, prefix="technician")

    return render(request, "create_employee.html", {
        "form": form, 
        "instructor_form": instructor_form,
        "cashier_form": cashier_form,
        "restocker_form": restocker_form,
        "technician_form": technician_form,
        "employee": employee, 
        "instructor": instructor, 
        "restocker": restocker, 
        "cashier": cashier, 
        "technician": technician,
    })

def create_instructor(request):
    if request.method == "POST":
        form = InstructorForm(request.POST)
        if form.is_valid():
            instructor = form.save()
            return redirect("/employees/" + str(instructor.employee_id), employee_id=id)
    else:
        form = InstructorForm()

    return render(request, "create_instructor.html", {"form": form})

def create_cashier(request):
    if request.method == "POST":
        form = CashierForm(request.POST)
        if form.is_valid():
            cashier = form.save()
            return redirect("/employees/" + str(cashier.employee_id), employee_id=id)
    else:
        form = CashierForm()

    return render(request, "create_cashier.html", {"form": form})

def create_restocker(request):
    if request.method == "POST":
        form = RestockerForm(request.POST)
        if form.is_valid():
            restocker = form.save()
            return redirect("/employees/" + str(restocker.employee_id), employee_id=id)
    else:
        form = RestockerForm()

    return render(request, "create_restocker.html", {"form": form})

def create_technician(request):
    if request.method == "POST":
        form = TechnicianForm(request.POST)
        if form.is_valid():
            technician = form.save()
            return redirect("/employees/" + str(technician.employee_id), employee_id=id)
    else:
        form = TechnicianForm()

    return render(request, "create_technician.html", {"form": form})