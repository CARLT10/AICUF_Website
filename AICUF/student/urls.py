from django.urls import path
from django.shortcuts import redirect

from .views import student_login, student_profile, application_page, registration_page, claim_attendance,student_event_history, student_logout, forgot_password_request, password_reset_confirm


urlpatterns = [
    # path('', lambda request: redirect('student_login')),  
    path('student_login/', student_login, name='student_login'),
    path('registration_page/', registration_page, name='registration_page'),   
    path('application_page/' , application_page, name='application_page'),
    path('student_profile/', student_profile, name='student_profile'),
    path('claim_attendance/', claim_attendance, name='claim_attendance'),
    path("event_history/", student_event_history, name="student_event_history"),
    path('logout/',student_logout, name='student_logout'),
     path("forgot-password/",forgot_password_request, name="forgot_password"),
    path("reset-password/<uidb64>/<token>/", password_reset_confirm, name="password_reset_confirm"),
]