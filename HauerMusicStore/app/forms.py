from django import forms
from .models import *

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        exclude = ["customer"]
        fields = [
            "customer",
            "instructor",
            "start_date",
            "end_date",
            "start_time",
            "duration",
            "instrument",
            "discount",
            "status",
        ]
        widgets = {
            "instrument": forms.TextInput(),
            "duration": forms.TextInput(),
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"})

        }

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class RestockOrderForm(forms.ModelForm):
    class Meta:
        model = RestockOrder
        exclude = ["product"]
        fields = [
            "product",
            "date",
            "quantity",
            "details",
            "status",
        ]
        widgets = {
            "quantity": forms.NumberInput(attrs={"min": 0, "step": "1"}),
            "date": forms.DateInput(attrs={"type": "date"})
        }

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "supplier",
            "category",
            "description",
            "price",
            "quantity",
            "status",
        ]
        widgets = {
            "name": forms.TextInput(),
            "price": forms.NumberInput(attrs={"min": 0, "step": "0.01"}),
            "quantity": forms.NumberInput(attrs={"min": 0, "step": "1"})
        }

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = [
            "name",
            "email",
            "phone",
            "description",
            "status"
        ]
    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        phone = phone.replace("(", "")
        phone = phone.replace(")", "")
        phone = phone.replace("-", "")
        phone = phone.replace(" ", "")

        if not phone.isdigit():
            raise forms.ValidationError("Phone must only contain numbers")
        if len(phone) != 10:
            raise forms.ValidationError("Phone must be 10 digits")
        clean_phone = "(" + phone[:3] + ") " + phone[3:6] + "-" + phone[-4:]
        return clean_phone

    def clean_name(self):
        name = self.cleaned_data.get("name")
        return name[0].upper() + name[1:].lower()

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data


class TechnicianForm(forms.ModelForm):
    class Meta:
        model = Technician
        fields = [
            "employee",
            "specialty",
            "status",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["employee"].queryset = Employee.objects.filter(
            status="active",
            technician__isnull=True
        )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class RestockerForm(forms.ModelForm):
    class Meta:
        model = Restocker
        fields = [
            "employee",
            "status",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["employee"].queryset = Employee.objects.filter(
            status="active",
            restocker__isnull=True
        )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class CashierForm(forms.ModelForm):
    class Meta:
        model = Cashier
        fields = [
            "employee",
            "register_password",
            "status",
        ]

        widgets = {
            "register_password": forms.TextInput(),

        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["employee"].queryset = Employee.objects.filter(
            status="active",
            cashier__isnull=True
        )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class InstructorForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = [
            "employee",
            "lesson_rate",
            "bio",
            "status",
        ]
        widgets = {
            "lesson_rate": forms.NumberInput(attrs={"min": 0, "step": "0.01"})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["employee"].queryset = Employee.objects.filter(
            status="active",
            instructor__isnull=True
        )

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            "first",
            "middle_initial",
            "last",
            "phone",
            "email",
            "date_of_birth",
            "hourly_rate",
            "status",
        ]
        widgets = {
            "first": forms.TextInput(),
            "middle_initial": forms.TextInput(),
            "last": forms.TextInput(),
            "phone": forms.TextInput(),
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "hourly_rate": forms.NumberInput(attrs={"min": 0, "step": "0.01"})
        }

    def clean_middle_initial(self):
        middle_inital = self.cleaned_data.get("middle_initial")
        if len(middle_inital) > 1:
            raise forms.ValidationError("Middle initial must be 1 character")
        return str.upper(middle_inital)

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        phone = phone.replace("(", "")
        phone = phone.replace(")", "")
        phone = phone.replace("-", "")
        phone = phone.replace(" ", "")

        if not phone.isdigit():
            raise forms.ValidationError("Phone must only contain numbers")
        if len(phone) != 10:
            raise forms.ValidationError("Phone must be 10 digits")
        clean_phone = "(" + phone[:3] + ") " + phone[3:6] + "-" + phone[-4:]
        return clean_phone

    def clean_first(self):
        first = self.cleaned_data.get("first")

        if not first:
            raise forms.ValidationError("First name required")

        return first[0].upper() + first[1:].lower()

    def clean_last(self):
        last = self.cleaned_data.get("last")

        if not last:
            raise forms.ValidationError("First name required")

        return last[0].upper() + last[1:].lower()

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not "@" in email:
            raise forms.ValidationError("Email must contain \"@\"")

        return email

    def clean_hourly_rate(self):
        hourly_rate = self.cleaned_data.get("hourly_rate")
        if hourly_rate < 0:
            raise forms.ValidationError("Hourly rate must be positive")
        return hourly_rate

    def clean(self):
        cleaned_data = super().clean()

        return cleaned_data


class RepairForm(forms.ModelForm):
    class Meta:
        model = Repair
        fields = [
            "technician",
            "customer",
            "date",
            "instrument_name",
            "serial_number",
            "brand",
            "problem_description",
            "repair_summary",
            "labor_hours",
            "status",
        ]
        widgets = {
            "instrument_name": forms.TextInput(),
            "serial_number": forms.TextInput(),
            "brand": forms.TextInput(),
            "date": forms.DateInput(attrs={"type": "date"})
        }

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "first",
            "middle_initial",
            "last",
            "phone",
            "email",
            "date_of_birth",
            "news_letter",
        ]
        widgets = {
            "first": forms.TextInput(),
            "middle_initial": forms.TextInput(),
            "last": forms.TextInput(),
            "phone": forms.TextInput(),
            "date_of_birth": forms.DateInput(attrs={"type": "date"})
        }

    def clean_middle_initial(self):
        middle_inital = self.cleaned_data.get("middle_initial")
        if len(middle_inital) > 1:
            raise forms.ValidationError("Middle initial must be 1 character")
        return str.upper(middle_inital)

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        phone = phone.replace("(", "")
        phone = phone.replace(")", "")
        phone = phone.replace("-", "")
        phone = phone.replace(" ", "")

        if not phone.isdigit():
            raise forms.ValidationError("Phone must only contain numbers and parentheses and dashes")
        if len(phone) != 10:
            raise forms.ValidationError("Phone must be 10 digits")
        clean_phone = "(" + phone[:3] + ") " + phone[3:6] + "-" + phone[-4:]
        return clean_phone

    def clean_first(self):
        first = self.cleaned_data.get("first")

        if not first:
            raise forms.ValidationError("First name required")

        return first[0].upper() + first[1:].lower()

    def clean_last(self):
        last = self.cleaned_data.get("last")

        if not last:
            raise forms.ValidationError("First name required")

        return last[0].upper() + last[1:].lower()

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not "@" in email:
            raise forms.ValidationError("Email must contain \"@\"")

        return email


    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get("email")
        news_letter = cleaned_data.get("news_letter")

        if not "@" in email:
            raise forms.ValidationError("Email must contain \"@\"")

        if not (news_letter == 0 or news_letter == 1):
            raise forms.ValidationError("Must be 0 (NO) or 1 (YES)")

        return cleaned_data