from django import forms
from django.utils import timezone

from .models import StudentRegistration, StudentApplication, ClaimAttendance
import re

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = StudentRegistration
        fields = ['register_number', 'password']

    def clean_register_number(self):
        register_number = self.cleaned_data.get('register_number')

        # Ensure register_number contains at least one letter and one number
        if not re.search(r'[A-Z]', register_number) or not re.search(r'\d', register_number):
            raise forms.ValidationError("Register number must contain both uppercase letters and numbers.")

        # Ensure only uppercase letters and numbers are used
        if not re.match(r'^[A-Z0-9]+$', register_number):
            raise forms.ValidationError("Register number can only contain uppercase letters and numbers.")

        return register_number


class StudentApplicationForm(forms.ModelForm):
    """Form for Student Application, including file uploads."""
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}),
        required=True  # Ensure it's required
    )
    register_number = forms.ModelChoiceField(
        queryset=StudentRegistration.objects.all(),
        empty_label="Select Register Number",
        help_text="Choose your register number from existing registrations."
    )
    class Meta:
        model = StudentApplication
        fields = [
            "register_number",
            "fullName",
            "phoneNumber",
            "email",
            "date_of_birth",
            "course",
            "department",
            "address",
            "shifts",
            "profile_picture",
            "declaration_form",
        ]



class ClaimAttendanceForm(forms.ModelForm):
    class Meta:
        model = ClaimAttendance
        exclude = ['register_number', 'status']  # ✅ Exclude `register_number` since we'll add it manually


# form for forgot password
class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(label="Enter your registered email", max_length=254, required=True)