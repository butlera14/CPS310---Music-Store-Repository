from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from django.utils import timezone
from decimal import Decimal

# Create your views here.
def home(request):
    return render(request, "home.html")

def create_student(request, id):
    customer = get_object_or_404(Customer, customer_id=id)
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.customer = customer
            obj.save()
            return redirect('/manage-customers/' + str(customer.customer_id))
    else:
        form = StudentForm()
    return render(request, 'create_student.html', {"form": form, "customer": customer})

def edit_student(request, id):
    student = get_object_or_404(Student, student_id=id)
    customer = get_object_or_404(Customer, customer_id=student.customer.customer_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.customer = customer
            obj.save()
            return redirect('/manage-customers/student/' + str(student.student_id), student_id=id)
    else:
        form = StudentForm(instance=student)
    return render(request, "create_student.html", {"form": form, "customer": customer})

def view_student(request, id):
    student = get_object_or_404(Student, student_id=id)
    return render(request, "view_student.html", {"student": student})

def edit_customer(request, id):
    customer = get_object_or_404(Customer, customer_id=id)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('/manage-customers/' + str(customer.customer_id), customer_id=id)
    else:
        form = CustomerForm(instance=customer)
    return render(request, "create_customer.html", {"form": form})

def view_customer(request, id):
    customer = get_object_or_404(Customer, customer_id=id)
    students = Student.objects.filter(customer_id = id)
    return render(request, "view_customer.html", {"customer": customer, "students": students})

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "manage_customers.html", {"customers": customers})

def restock_order_list(request):
    orders = RestockOrder.objects.all().order_by("date")
    return render(request, "restock_orders.html", {"orders": orders})

def create_restock_order(request, id):
    product = get_object_or_404(Product, product_id=id)
    if request.method == "POST":
        form = RestockOrderForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.product = product
            obj.save()
            product.quantity += obj.quantity
            product.save()
            return redirect('/manage-products/' + str(product.product_id))
    else:
        form = RestockOrderForm()
    return render(request, 'create_restock_order.html', {"form": form, "product": product})

def view_supplier(request, id):
    supplier = get_object_or_404(Supplier, supplier_id=id)
    products = Product.objects.filter(supplier_id = id)
    return render(request, "view_supplier.html", {"supplier": supplier, "products": products})

def edit_supplier(request, id):
    supplier = get_object_or_404(Supplier, supplier_id=id)

    if request.method == "POST":
        form = SupplierForm(request.POST, instance=supplier)

        if form.is_valid():
            supplier = form.save()
            return redirect("/manage-products/suppliers/" + str(supplier.supplier_id), supplier_id=id)
    else:
        form = SupplierForm(instance=supplier)
    return render(request, "create_supplier.html", {"form": form})

def edit_product(request, id):
    product = get_object_or_404(Product, product_id=id)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('manage-products/' + str(product.product_id))
    else:
        form = ProductForm(instance=product)
    return render(request, "create_product.html", {"form": form})

def view_product(request, id):
    product = get_object_or_404(Product, product_id=id)
    return render(request, "view_product.html", {
        "product": product,
        })

def manage_products(request):
    category_id = request.GET.get("category")

    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    categories = Category.objects.all()

    return render(request, 'manage_products.html', {
    'products': products,
    'categories': categories
})

def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'manage_suppliers.html', {'suppliers': suppliers})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return redirect('/manage-products/' + str(product.product_id))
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
            employees = Employee.objects.filter(instructor__isnull=False, instructor__status="active")
        case 'restocker':
            employees = Employee.objects.filter(restocker__isnull=False, restocker__status="active")
        case 'cashier':
            employees = Employee.objects.filter(cashier__isnull=False, cashier__status="active")
        case 'technician':
            employees = Employee.objects.filter(technician__isnull=False, technician__status="active")
        case _:
            employees = Employee.objects.all()
    return render(request, 'employees.html', {'employees': employees})

def product_list(request):
    category_id = request.GET.get("category")

    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    categories = Category.objects.all()

    return render(request, 'manage_products.html', {
        'products': products,
        'categories': categories
    })

def create_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/manage-customers/")
    else:
        form = CustomerForm()

    return render(request, "create_customer.html", {"form": form})

def repair_list(request):
    repairs = Repair.objects.all().filter(status='active').order_by('date')
    return render(request, "manage_repairs.html", {'repairs': repairs})

def create_repair(request):
    if request.method == "POST":
        form = RepairForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/manage-repairs")
    else:
        form = RepairForm()

    return render(request, "create_repair.html", {"form": form})

def add_to_cart(request, product_id):
    product = Product.objects.get(product_id=product_id)

    cart = request.session.get("cart", {})

    pid = str(product_id)
    current_qty = cart.get(pid, 0)

    if current_qty >= product.quantity:
        return redirect("/manage-products/")

    cart[pid] = current_qty + 1

    request.session["cart"] = cart

    return redirect("/manage-products")

def edit_repair(request, id):
    repair = get_object_or_404(Repair, repair_id=id)
    if request.method == "POST":
        form = RepairForm(request.POST, instance=repair)
        if form.is_valid():
            form.save()
            return redirect("/manage-repairs")
    else:
        form = RepairForm(instance=repair)

    return render(request, "create_repair.html", {"form": form})


def view_repair(request, id):
    repair = get_object_or_404(Repair, repair_id=id)
    return render(request, "view_repair.html", {"repair": repair})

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

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def category_products(request, category_id):
    category = get_object_or_404(Category, category_id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'category_products.html', {
        'category': category,
        'products': products
    })

def get_cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        cart, created = Cart.objects.get_or_create(user=None)
    return cart

def cart_view(request):
    cart = request.session.get("cart", {})
    items = []
    total = Decimal("0.00")

    for product_id, quantity in cart.items():
        product = Product.objects.get(product_id=product_id)

        price = Decimal(str(product.price))
        subtotal = price * quantity
        total += subtotal
        items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal
        })

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })

def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    request.session["cart"] = cart
    return redirect("cart")

def checkout(request):
    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart")

    cashier = Cashier.objects.first()

    if cashier is None:
        return redirect("cart")
    transaction = Transaction.objects.create(
        cashier=cashier,
        date=timezone.now().date(),
        status="active"
    )

    total = Decimal("0.00")

    for product_id, quantity in cart.items():
        product = Product.objects.get(product_id=product_id)

        if product.quantity < quantity:
            return redirect("cart")

        price = Decimal(str(product.price))
        total += price * quantity

        TransactionItem.objects.create(
            transaction=transaction,
            product=product,
            quantity=quantity,
            status="active"
        )

        product.quantity -= quantity
        product.save()

    request.session["cart"] = {}

    return redirect("view_transaction", id=transaction.transaction_id)

def view_transactions(request):
    transactions = Transaction.objects.all().order_by("-date")
    return render(request, "transaction.html", {
        "transactions": transactions
    })

def view_transaction(request, id):
    transaction = get_object_or_404(Transaction, transaction_id=id)
    items = TransactionItem.objects.filter(transaction=transaction)

    item_list = []
    total = Decimal("0.00")

    for item in items:
        price = Decimal(str(item.product.price))
        subtotal = price * item.quantity
        total += subtotal

        item_list.append({
            "product": item.product,
            "quantity": item.quantity,
            "subtotal": subtotal
        })

    return render(request, "transaction_detail.html", {
        "transaction": transaction,
        "items": item_list,
        "total": total
    })

def about_us(request):
    return render(request, "about_us.html")

def contact_us(request):
    return render(request, "contact_us.html")

def home(request):
    return render(request, "home.html")