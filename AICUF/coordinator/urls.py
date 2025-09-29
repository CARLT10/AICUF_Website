from django.urls import path
from django.shortcuts import render, redirect
from .views import coordinator_login, coordinator_homepage,coordinator_logout, coordinator_eventreportlist, coordinator_eventbudgetlist, coordinator_monthlybudget, coordinator_attendance_list, coordinator_student_list, coordinator_report_template

urlpatterns = [
    path("coordinator_homepage/", coordinator_homepage, name="coordinator_homepage"),
    path("coordinator_login/", coordinator_login, name="coordinator_login"),
    path('coordinator_eventreportlist/', coordinator_eventreportlist, name='coordinator_eventreportlist'),
    path("coordinator_eventbudgetlist/", coordinator_eventbudgetlist, name="coordinator_eventbudgetlist"),
    path('coordinator_monthlybudget/', coordinator_monthlybudget, name='coordinator_monthlybudget'),
    path('coordinator_attendance_list/', coordinator_attendance_list, name="coordinator_attendance_list"),
    path('coordinator_student_list/', coordinator_student_list, name="coordinator_student_list"),
    path('coordinator_reports/', coordinator_report_template, name='coordinator_report_template'),
    path('logout/',coordinator_logout, name='coordinator_logout'),

]
