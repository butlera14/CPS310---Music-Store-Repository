from django.shortcuts import render, redirect
from .models import *
from .forms import *

# Create your views here.
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees.html', {'employees': employees})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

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

def add_to_cart(request, product_id):
    product = Product.objects.get(product_id=product_id)

    cart = request.session.get("cart", {})

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    request.session["cart"] = cart

    return redirect("product_list")