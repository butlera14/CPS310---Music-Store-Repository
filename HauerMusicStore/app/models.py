# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()
    first_name = models.CharField(max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)



class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True, blank=True, null=False)
    first = models.TextField()
    middle_initial = models.TextField(blank=True, null=True, max_length=1)
    last = models.TextField()
    phone = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    email = models.EmailField()
    news_letter = models.IntegerField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'customers'


class DjangoAdminLog(models.Model):
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    action_time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True, blank=True, null=False)
    first = models.TextField()
    middle_initial = models.TextField(blank=True, null=True, max_length=1)
    last = models.TextField()
    phone = models.TextField()
    email = models.EmailField()
    date_of_birth = models.DateField()
    hourly_rate = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'employees'


class Cashier(models.Model):
    employee = models.OneToOneField(Employee, models.DO_NOTHING, primary_key=True, blank=True, null=False)
    register_password = models.TextField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'cashiers'


class Technician(models.Model):
    employee = models.OneToOneField(Employee, models.DO_NOTHING, primary_key=True, blank=True, null=False)
    specialty = models.TextField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'technicians'


class Instructor(models.Model):
    employee = models.OneToOneField(Employee, models.DO_NOTHING, primary_key=True, blank=True, null=False)
    bio = models.TextField()
    lesson_rate = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'instructors'


class GiftCard(models.Model):
    card_id = models.AutoField(primary_key=True, blank=True, null=False)
    card_number = models.TextField(unique=True, max_length=16)
    card_pin = models.TextField(max_length=6)
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    expiration_date = models.DateField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'gift_cards'



class PracticeRoom(models.Model):
    room_id = models.AutoField(primary_key=True, blank=True, null=False)
    room_number = models.TextField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'practice_rooms'


class RegisterSession(models.Model):
    session_id = models.AutoField(primary_key=True, blank=True, null=False)
    cashier = models.ForeignKey(Cashier, models.DO_NOTHING)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    start_balance = models.DecimalField(max_digits=10, decimal_places=2)
    end_balance = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'register_sessions'


class Repair(models.Model):
    repair_id = models.AutoField(primary_key=True, blank=True, null=False)
    technician = models.ForeignKey(Technician, models.DO_NOTHING)
    customer = models.ForeignKey(Customer, models.DO_NOTHING)
    date = models.DateField()
    instrument_name = models.TextField(blank=True, null=True)
    serial_number = models.TextField(blank=True, null=True)
    brand = models.TextField(blank=True, null=True)
    problem_description = models.TextField(blank=True, null=True)
    repair_summary = models.TextField(blank=True, null=True)
    labor_hours = models.FloatField(blank=True, null=True)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'repairs'


class Reservation(models.Model):
    reservation_id = models.AutoField(primary_key=True, blank=True, null=False)
    instructor = models.ForeignKey(Instructor, models.DO_NOTHING)
    room = models.ForeignKey(PracticeRoom, models.DO_NOTHING)
    date = models.DateField()
    start_time = models.TimeField()
    duration = models.TimeField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'reservations'


class Restocker(models.Model):
    employee = models.OneToOneField(Employee, models.DO_NOTHING, primary_key=True, blank=True, null=False)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'restockers'


class Student(models.Model):
    student_id = models.AutoField(primary_key=True, blank=True, null=False)
    customer = models.ForeignKey(Customer, models.DO_NOTHING)
    instructor = models.ForeignKey(Instructor, models.DO_NOTHING)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    instrument = models.TextField(blank=True, null=True)
    start_time = models.TimeField()
    duration = models.TimeField()
    discount = models.DecimalField(blank=True, null=True, max_digits=5, decimal_places=2)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'students'


class Supplier(models.Model):
    supplier_id = models.AutoField(primary_key=True, blank=True, null=False)
    name = models.TextField()
    email = models.EmailField(blank=True, null=True)
    phone = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'suppliers'


class Product(models.Model):
    product_id = models.AutoField(primary_key=True, blank=True, null=False)
    supplier = models.ForeignKey(Supplier, models.DO_NOTHING)
    name = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    quantity = models.IntegerField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'products'


class RestockOrder(models.Model):
    restock_id = models.AutoField(primary_key=True, blank=True, null=False)
    product = models.ForeignKey(Product, models.DO_NOTHING)
    quantity = models.IntegerField()
    details = models.TextField(blank=True, null=True)
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'restock_orders'


class Transaction(models.Model):
    transaction_id = models.AutoField(primary_key=True, blank=True, null=False)
    cashier = models.ForeignKey(Cashier, models.DO_NOTHING)
    date = models.DateField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'transactions'


class TransactionItem(models.Model):
    transaction_item_id = models.AutoField(primary_key=True, blank=True, null=False)
    transaction = models.ForeignKey(Transaction, models.DO_NOTHING)
    product = models.ForeignKey(Product, models.DO_NOTHING)
    quantity = models.IntegerField()
    status = models.TextField()

    class Meta:
        managed = False
        db_table = 'transaction_items'