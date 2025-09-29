from django.urls import path
from . import views


urlpatterns = [
    path("login/", views.admin_login, name="admin_login"),
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("logout/",views. admin_logout, name="admin_logout"),
# student management system urls
    path('students/', views.student_list, name='student_list'),
    path('student_list/', views.stu_list2, name='stu_list2'),
    path('students/edit/<str:register_number>/', views.edit_student, name='edit_student'),
    path('students/delete/<str:register_number>/', views.delete_student, name='delete_student'),
# announcements management system urls
    path('announcements/', views.announcement_list, name='announcement_list'),
    path('announcements/add/', views.add_announcement, name='add_announcement'),
    path('announcements/edit/<int:announcement_id>/', views.edit_announcement, name='edit_announcement'),
    path('announcements/delete/<int:announcement_id>/', views.delete_announcement, name='delete_announcement'),
# event report management urls
    path("admin/event-reports/", views.admin_event_reports, name="admin_event_reports"),
    path("admin/delete-event-reports/", views.delete_event_reports, name="delete_event_reports"),
# newsletter report management urls
    path('admin/reports/', views.template_view_reports, name='template_view_reports'),
    path('admin/reports/edit/<int:report_id>/', views.template_edit_report, name='template_edit_report'),
    path('admin/reports/delete/<int:report_id>/', views.template_delete_report, name='template_delete_report'),
# budget managemnet urls
    path('budgets/', views.budget_list, name='budget_list'),
    path('budgets/<int:budget_id>/edit/', views.edit_budget, name='edit_budget'),
    path('budgets/<int:pk>/delete/', views.delete_budget, name='delete_budget'),
# event management urls
    path('admin/events/', views.event_management, name='event_management'),
    path('admin/events/add/', views.add_event, name='add_event'),
    path('admin/events/edit/<int:event_id>/',views. edit_event, name='edit_event'),
    path('admin/events/delete/<int:event_id>/', views.delete_event, name='delete_event'),
# council member management urls
    path('manage-council/',views. manage_council, name='manage_council'),
    path('edit/<int:pk>/', views.edit_council_member, name='edit_council'),
    path('delete/<int:pk>/', views.delete_council, name='delete_council'),
# coordinators management urls
    path('manage-coordinators/', views.manage_coordinators, name='manage_coordinators'),
    path('edit-coordinator/<int:pk>/', views.edit_coordinator, name='edit_coordinator'),
    path('delete-coordinator/<int:pk>/', views.delete_coordinator, name='delete_coordinator'),
# team contact management
    path('manage-team/', views.manage_team, name='manage_team'),
    path('edit-team/<int:pk>/', views.edit_team_member, name='edit_team_member'),
    path('delete-team/<int:pk>/', views.delete_team_member, name='delete_team_member'),
# managing feedback
 path('feedback/', views.feedback_list, name='feedback_list'),
    path('feedback/delete/<int:pk>/', views.delete_feedback, name='delete_feedback'),
]

