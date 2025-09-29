from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.urls import reverse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
def coordinator_login(request):
    if request.method == "POST":  
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "coordinator" and password == "Coordinator_sju@1234":  # Example condition
            messages.success(request, "Login successful!")
            return redirect("coordinator_homepage")  # Change to your actual dashboard URL name
        else:
            messages.error(request, "Invalid username or password.")
            return render(request, "coordinator/coordinator_login.html")

    # Ensure GET requests return a response
    return render(request, "coordinator/coordinator_login.html")

def coordinator_homepage(request):
    return render(request, "coordinator/coordinator_homepage.html")  


# views for eventreportlist
from council.models import EventReport
from django.db.models import Q

def coordinator_eventreportlist(request):
    query = request.GET.get('q', '')
    reports = EventReport.objects.all()

    if query:
        reports = reports.filter(
            Q(event_title__icontains=query) |
            Q(event_date__icontains=query)  # YYYY-MM-DD format
        )

    context = {
        'reports': reports,
    }
    return render(request, 'coordinator/coordinator_eventreportlist.html', context)


# views for eventbudgetlist
from council.models import EventBudget
from council.forms import EventBudgetFilterForm
def coordinator_eventbudgetlist(request):
    form = EventBudgetFilterForm(request.GET)
    event_budgets = EventBudget.objects.all().order_by("-event_date")


    if form.is_valid() and form.cleaned_data.get("event_month"):
        event_budgets = event_budgets.filter(
            event_month=form.cleaned_data["event_month"]
        )


    return render( request,"coordinator/coordinator_eventbudgetlist.html",{"event_budgets": event_budgets, "form": form},)




# views for monthlybudget
# views for monthlybudget
from django.shortcuts import render
from django.db.models import Sum
from council.models import EventBudget
from datetime import datetime
def coordinator_monthlybudget(request):
    events = []
    total_monthly_budget = 0
    selected_month = request.GET.get("month")   
    selected_year = request.GET.get("year")


    if selected_month and selected_year:
        events = EventBudget.objects.filter(
            event_date__year=int(selected_year),
            event_month=int(selected_month)
        ).values("title", "event_date", "total_amount")


        total_monthly_budget = events.aggregate(total=Sum("total_amount"))["total"] or 0


    context = {
        "events": events,
        "total_monthly_budget": total_monthly_budget,
    }
    return render(request, "coordinator/coordinator_monthlybudget.html", context)


# views for attendance_list
from council.models import EventAttendance
from django.db.models import Q

def coordinator_attendance_list(request):
    search_query = request.GET.get('q', '').strip()
    
    if search_query:
        events = EventAttendance.objects.filter(
            Q(event_name__icontains=search_query) |
            Q(event_date__icontains=search_query)
        ).prefetch_related('attendees')
    else:
        events = EventAttendance.objects.all().prefetch_related('attendees')

    return render(request, 'coordinator/coordinator_attendance_list.html', {
        'events': events,
        'search_query': search_query
    })



from django.db.models import Q
from student.models import StudentApplication
def coordinator_student_list(request):
    search_query = request.GET.get("search", "").strip()  # Get the search input and remove extra spaces
    students = StudentApplication.objects.all()


    if search_query:
        students = students.filter(
            Q(register_number__register_number__icontains=search_query) |
            Q(fullName__icontains=search_query) |
            Q(department__icontains=search_query)
        )


    return render(request, "coordinator/coordinator_student_list.html", {
        "students": students,
        "search_query": search_query   
    })


# views for report template
from django.core.paginator import Paginator
from council.models import ReportTemplate
from council.forms import ReportTemplateForm

def coordinator_report_template(request):
    search_query = request.GET.get('search', '')
    reports = ReportTemplate.objects.filter(title__icontains=search_query) | ReportTemplate.objects.filter(date__icontains=search_query)
    paginator = Paginator(reports, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'coordinator/coordinator_report_template.html', {'page_obj': page_obj, 'search_query': search_query})

from django.contrib.auth import logout

def coordinator_logout(request):
    logout(request)
    request.session.flush()  # Clear session data
    return redirect('coordinator_login')