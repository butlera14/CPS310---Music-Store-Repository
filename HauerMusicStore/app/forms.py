from django import forms
from .models import *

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
            "news_letter",
        ]
        widgets = {
            "first": forms.TextInput(),
            "middle_initial": forms.TextInput(),
            "last": forms.TextInput(),
            "phone": forms.TextInput()
        }

    def clean_middle_initial(self):
        middle_inital = self.cleaned_data.get("middle_initial")
        if len(middle_inital) != 1:
            raise forms.ValidationError("Middle initial must be 1 character")
        return str.upper(middle_inital)

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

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