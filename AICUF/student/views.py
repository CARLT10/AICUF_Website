from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import RegistrationForm, StudentApplicationForm, ClaimAttendanceForm
from .models import StudentRegistration, StudentApplication, ClaimAttendance
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.decorators import login_required
from django import forms
from django.http import JsonResponse  # ✅ Correct
import sys
from django.contrib.auth.models import User







# Simple Login Form (Since RegistrationForm is ModelForm)
class LoginForm(forms.Form):
    register_number = forms.CharField(max_length=20)
    password = forms.CharField(widget=forms.PasswordInput)

from django.contrib.auth import login, get_backends
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import StudentRegistration  # Ensure this is the correct import
# View for student login
def student_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            register_number = form.cleaned_data['register_number']
            password = form.cleaned_data['password']

            try:
                student = StudentRegistration.objects.get(register_number=register_number)

                if check_password(password, student.password):
                    # ✅ Ensure user exists in Django's User model
                    user, created = User.objects.get_or_create(username=register_number)
                    
                    # ✅ Explicitly set authentication backend
                    backend = get_backends()[0]  # Pick the first authentication backend
                    user.backend = f"{backend.__module__}.{backend.__class__.__name__}"

                    # ✅ Log the user in
                    login(request, user)

                    # ✅ Store session data
                    request.session['register_number'] = register_number  
                    return redirect('student_profile')  

                else:
                    messages.error(request, "Incorrect password.")
                    return redirect('student_login')  

            except StudentRegistration.DoesNotExist:
                messages.error(request, "Register number not found.")
                return redirect('student_login')

    else:
        form = LoginForm()

    return render(request, 'student/student_login.html', {'form': form})




#view for registration page
def registration_page(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # Hash the password before saving
            student = form.save(commit=False)
            student.password = make_password(form.cleaned_data['password'])
            student.save()

            messages.success(request, "Registration successful!")
            return redirect('application_page')  # Redirect to the application page
        else:
            messages.error(request, "Registration failed. Register Number Already exists.")
    else:
        form = RegistrationForm()

    return render(request, 'student/registration_page.html', {'form': form})


#view for application page
# def application_page(request):
#     """Handles student application form submission and file uploads."""
#     if request.method == "POST":
#         print("🟢 Received POST request:", request.POST)
#         print("📌 FILES:", request.FILES)

#         form = StudentApplicationForm(request.POST, request.FILES)
#         if form.is_valid():
#             print("✅ Form is valid. Saving data...")
#             student_application = form.save(commit=False) 
#             student_application.register_number = form.cleaned_data["register_number"]
            

#             gender = request.POST.get("gender") 
#             if gender:  
#                 student_application.gender = gender  

                
#             student_application.save()  
#             print("✅ Data saved to database!")
#             messages.success(request, "Application submitted successfully!")
#             return redirect("student_login") 
#         else:
#             print("❌ Form errors:", form.errors.as_json())  s
#             messages.error(request, "Please correct the errors below.")

#     else:
#         form = StudentApplicationForm() e

#     return render(request, "student/application_page.html", {"form": form})  

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentApplicationForm
from .models import StudentApplication
import datetime
# view for application page
def application_page(request):
    """Handles student application form submission and file uploads."""
    if request.method == "POST":
        print("🟢 Received POST request:", request.POST)
        print("📌 FILES:", request.FILES)


        form = StudentApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            print("✅ Form is valid. Saving data...")
            student_application = form.save(commit=False)  # Don't commit yet
            # Explicitly set register_number if needed
            student_application.register_number = form.cleaned_data["register_number"]


            student_application.save()  # Corrected: Save the instance
            print("✅ Data saved to database!")
            messages.success(request, "Application submitted successfully!")
            return redirect("student_login")  # Redirect to student_login page
        else:
            print("❌ Form errors:", form.errors.as_json())  # Print detailed errors
            messages.error(request, "Please correct the errors below.")


    else:
        form = StudentApplicationForm()  # No indentation issue here


    return render(
        request, "student/application_page.html", {"form": form}
    )  # Render is correctly placed





#view for student profile
def student_profile(request):
    if 'register_number' not in request.session:
        messages.error(request, "Please log in first.")
        return redirect('student_login')  # Redirect to login if session expired

    register_number = request.session['register_number']
    
    try:
        student = StudentRegistration.objects.get(register_number=register_number)
        student_details = StudentApplication.objects.get(register_number=student)

        return render(request, 'student/student_profile.html', {
            'student': student,  # Pass StudentRegistration instance
            'student_details': student_details  # Pass StudentApplication instance (previously student_application)
        })
    
    except StudentRegistration.DoesNotExist:
        messages.error(request, "Student not found.")
        return redirect('student_login')
    except StudentApplication.DoesNotExist:
        messages.error(request, "Application details not found.")
        return redirect('student_login')

    return render(request, 'student/student_profile.html', {'student': student, 'student_details': student_details})

from django.contrib.auth.decorators import login_required
# from .models import StudentRegistration



#view for claimattendance
@login_required
def claim_attendance(request):
    print(f"🔍 Request Method: {request.method}")
    print(f"🔍 GET Data: {request.GET}")
    print(f"🔍 POST Data: {request.POST}")

    # ✅ Handle "Load Requests" functionality separately
    if 'load_requests' in request.GET:
        print("✅ Load Requests Triggered!")
        claims = ClaimAttendance.objects.filter(register_number=request.user.username).values(
            'event_name', 'from_date', 'to_date', 'sessions_missed', 'status'
        )
        # print(f"🔹 Claims Data: {list(claims)}")
        return JsonResponse(list(claims), safe=False)

    # ✅ Handle form submission logic
    if request.method == 'POST':
        form = ClaimAttendanceForm(request.POST)
        if form.is_valid():
            claim = form.save(commit=False)
            try:
                claim.register_number = StudentRegistration.objects.get(register_number=request.session['register_number'])
            except StudentRegistration.DoesNotExist:
                messages.error(request, "Error: Student registration not found.")
                return redirect('claim_attendance')

            claim.save()
            messages.success(request, "Your claim attendance request has been successfully submitted.")
            return redirect('claim_attendance')
        else:
            print("❌ Form errors:", form.errors)
            messages.error(request, "Error submitting the form. Please check the details.")

    # ✅ Default GET behavior to render the claim attendance form
    form = ClaimAttendanceForm()
    return render(request, 'student/claim_attendance.html', {'form': form})


# views for events partcipated
from council.models import EventAttendance
def student_event_history(request):
    register_number = request.session.get('register_number')

    if not register_number:
        return redirect('student_login')  

    try:
        student = StudentRegistration.objects.get(register_number=register_number)
        attended_events = EventAttendance.objects.filter(attendees__student=student)
    except StudentRegistration.DoesNotExist:
        attended_events = []

    return render(request, "student/event_history.html", {"events": attended_events})


from django.contrib.auth import logout

def student_logout(request):
    logout(request)
    request.session.flush()  # Clear session data
    return redirect('student_login')



# for forgot passsword
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.urls import reverse
from student.utils import password_reset_token  # ✅ Correct import
  # Import custom token generator

def forgot_password_request(request):
    if request.method == "POST":
        email = request.POST.get("email")

        try:
            student = StudentApplication.objects.get(email=email)
            student_registration = StudentRegistration.objects.get(register_number=student.register_number)

            # Generate token
            uid = urlsafe_base64_encode(force_bytes(student_registration.register_number))
            token = password_reset_token.make_token(student_registration)

            # Create reset URL
            reset_url = request.build_absolute_uri(reverse('password_reset_confirm', args=[uid, token]))

            # Send email
            send_mail(
                "Password Reset Request",
                f"Hello {student.fullName},\n\nClick the link below to reset your password:\n{reset_url}\n\nIf you did not request this, ignore this email.",
                "noreply@yourdomain.com",
                [email],
                fail_silently=False,
            )

            messages.success(request, "A password reset link has been sent to your email.")
            return redirect("student_login")

        except StudentApplication.DoesNotExist:
            messages.error(request, "Email not found. Please enter a registered email.")
        except StudentRegistration.DoesNotExist:
            messages.error(request, "User registration details not found. Contact support.")

    return render(request, "student/forgot_password.html")



# view for password reset
def password_reset_confirm(request, uidb64, token):
    try:
        register_number = urlsafe_base64_decode(uidb64).decode()
        student_registration = StudentRegistration.objects.get(register_number=register_number)
    except (StudentRegistration.DoesNotExist, ValueError):
        messages.error(request, "Invalid reset link.")
        return redirect("student_login")

    # Validate token
    if not password_reset_token .check_token(student_registration, token):
        messages.error(request, "Invalid or expired token.")
        return redirect("student_login")

    if request.method == "POST":
        new_password = request.POST["new_password"]
        confirm_password = request.POST["confirm_password"]

        if new_password == confirm_password:
            student_registration.password = make_password(new_password)  # Hash new password
            student_registration.save()
            messages.success(request, "Your password has been successfully reset.")
            return redirect("student_login")
        else:
            messages.error(request, "Passwords do not match.")

    return render(request, "student/password_reset_confirm.html")
