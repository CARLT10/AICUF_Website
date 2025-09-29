from django.urls import path
from django.shortcuts import render, redirect
from .views import councillogin, councilhomepage, eventreport, eventreportlist, budgetinterface, eventsbudget, eventbudgetlist, monthlybudget, mark_attendance, attendance_list, manage_claims, update_claim_status, generate_certificate, submit_report, view_reports, edit_report, council_logout,edit_event_report, delete_claim

urlpatterns = [
    # path('', lambda request: redirect('councillogin')),
    path('council/councillogin/', councillogin, name='councillogin'),
    path('councilhomepage/', councilhomepage, name='councilhomepage'),
    path("eventreport/", eventreport, name="eventreport"),
    path('council/eventreportlist/', eventreportlist, name='eventreportlist'),
    path("budgetinterface/", budgetinterface, name="budgetinterface"),
    path("eventbudget/", eventsbudget, name="eventbudget"),
    path("eventbudgetlist/", eventbudgetlist, name="eventbudgetlist"),  
    path('monthlybudget/', monthlybudget, name='monthlybudget'),
    path('attendance/', mark_attendance, name="attendance"),
    path('council/council_attendance_list/', attendance_list, name="attendance_list"),
    path('manage_claims/', manage_claims, name='manage_claims'),
    path('update_claim_status/<int:claim_id>/', update_claim_status, name='update_claim_status'),
    path('generate-certificate/', generate_certificate, name='generate_certificate'),
    path('submit/', submit_report, name='submit_report'),
    path('reports/', view_reports, name='view_reports'),
    path('edit/<int:report_id>/', edit_report, name='edit_report'),
    path("event/edit/<int:report_id>/", edit_event_report, name="edit_event_report"),
    path('logout/', council_logout, name='council_logout'),
    path('delete-claim/<int:claim_id>/', delete_claim, name='delete_claim'),

]