from django.contrib import admin
from .models import *
from .models import InstrumentCategory

# Register your models here.
admin.site.register(Student)
admin.site.register(Employee)
admin.site.register(Instructor)
admin.site.register(Customer)
admin.site.register(Reservation)
admin.site.register(Cashier)
admin.site.register(GiftCard)
admin.site.register(PracticeRoom)
admin.site.register(Product)
admin.site.register(RegisterSession)
admin.site.register(Repair)
admin.site.register(RestockOrder)
admin.site.register(Restocker)
admin.site.register(Supplier)
admin.site.register(Technician)
admin.site.register(TransactionItem)
admin.site.register(Transaction)
admin.site.register(InstrumentCategory)