# Create your views here.

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, get_backends


# views fro admin-login
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # ✅ Ensure correct authentication backend is used
            backend = get_backends()[0]  # Pick the first backend (ModelBackend)
            user.backend = f"{backend.__module__}.{backend.__class__.__name__}"
            
            login(request, user)  # ✅ Log the user in with the correct backend
            return redirect("admin_dashboard")

        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "admin_panel/login.html")


@login_required(login_url="admin_login")  # ✅ Ensures only logged-in users can access
def admin_dashboard(request):
    user = request.user  # ✅ Get the authenticated user
    
    if not user.is_superuser:  
        logout(request)  # ✅ Logs out non-superuser users
        return redirect("admin_login")  # ✅ Redirect to admin login

    return render(request, "admin_panel/dashboard.html", {"user": user})  # ✅ Pass user data to template

def admin_logout(request):
    logout(request)
    return redirect("admin_login")

# view for list of students
from student.models import StudentApplication, StudentRegistration

def student_list(request):
    """Admin view to list all students"""
    students = StudentApplication.objects.all()
    return render(request, 'admin_panel/student_list.html', {'students': students})

# view for trial student list
from django.db.models import Q
from student.models import StudentApplication
def stu_list2(request):
    search_query = request.GET.get("search", "").strip()  # Get the search input and remove extra spaces
    students = StudentApplication.objects.all()


    if search_query:
        students = students.filter(
            Q(register_number__register_number__icontains=search_query) |
            Q(fullName__icontains=search_query) |
            Q(department__icontains=search_query)
        )


    return render(request, "admin_panel/stu_list2.html", {
        "students": students,
        "search_query": search_query   
    })



# view for edit student details
def edit_student(request, register_number):
    """Admin view to edit student details"""
    student = get_object_or_404(StudentApplication, register_number=register_number)

    if request.method == 'POST':
        student.fullName = request.POST.get('fullName')
        student.phoneNumber = request.POST.get('phoneNumber')
        student.email = request.POST.get('email')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.course = request.POST.get('course')
        student.department = request.POST.get('department')
        student.address = request.POST.get('address')
        student.shifts = request.POST.get('shifts')
        student.gender = request.POST.get('gender')

        student.save()
        messages.success(request, "Student details updated successfully!")
        return redirect('stu_list2')

    return render(request, 'admin_panel/edit_student.html', {'student': student})


# view for deleting student
def delete_student(request, register_number):
    """Admin view to delete a student completely"""
    student = get_object_or_404(StudentApplication, register_number=register_number)

    if request.method == 'POST':
        # Delete both StudentApplication and StudentRegistration
        student_reg = StudentRegistration.objects.filter(register_number=register_number)
        student.delete()
        student_reg.delete()

        messages.success(request, "Student deleted successfully!")
        return redirect('stu_list2')

    return render(request, 'admin_panel/delete_student.html', {'student': student})



# views for adding, editing, deleting announcements
from .models import Announcement
# View to display all announcements
def announcement_list(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/announcement_list.html', {'announcements': announcements})

# View to add a new announcement
def add_announcement(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        Announcement.objects.create(title=title, content=content)
        messages.success(request, "Announcement added successfully!")
        return redirect('announcement_list')

    return render(request, 'admin_panel/add_announcement.html')

# View to edit an existing announcement
def edit_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)
    
    if request.method == 'POST':
        announcement.title = request.POST['title']
        announcement.content = request.POST['content']
        announcement.save()
        messages.success(request, "Announcement updated successfully!")
        return redirect('announcement_list')

    return render(request, 'admin_panel/edit_announcement.html', {'announcement': announcement})

# View to delete an announcement
def delete_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)
    announcement.delete()
    messages.success(request, "Announcement deleted successfully!")
    return redirect('announcement_list')



# views for event report management
from django.http import JsonResponse
from council.models import EventReport
from django.db.models import Q  # Import Q for search functionality

def admin_event_reports(request):
    search_query = request.GET.get("search", "")

    if search_query:
        reports = EventReport.objects.filter(
            Q(event_title__icontains=search_query) | 
            Q(event_date__icontains=search_query)
        )
    else:
        reports = EventReport.objects.all()

    return render(request, "admin_panel/admin_event_reports.html", {"reports": reports})

def delete_event_reports(request):
    if request.method == "POST":
        report_ids = request.POST.getlist("report_ids[]")
        
        if report_ids:
            EventReport.objects.filter(id__in=report_ids).delete()
            return JsonResponse({"message": "Selected reports deleted successfully!"})
        else:
            return JsonResponse({"message": "No reports selected for deletion."}, status=400)

    return JsonResponse({"message": "Invalid request."}, status=400)




# views for newsletter
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from council.models import ReportTemplate
from .forms import ReportTemplateForm
from django.contrib.auth.decorators import user_passes_test

# Helper function to restrict access to admin only
def is_admin(user):
    return user.is_authenticated and user.is_superuser

@user_passes_test(is_admin)
def template_view_reports(request):
    """Admin view to manage reports."""
    search_query = request.GET.get('search', '')
    reports = ReportTemplate.objects.filter(title__icontains=search_query) | ReportTemplate.objects.filter(date__icontains=search_query)
    
    paginator = Paginator(reports, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'admin_panel/view_reports.html', {'page_obj': page_obj, 'search_query': search_query})

@user_passes_test(is_admin)
def template_edit_report(request, report_id):
    """Admin can edit a report."""
    report = get_object_or_404(ReportTemplate, id=report_id)

    if request.method == 'POST':
        form = ReportTemplateForm(request.POST, instance=report)
        if form.is_valid():
            form.save()
            messages.success(request, "Report updated successfully!")
            return redirect('template_view_reports')
    else:
        form = ReportTemplateForm(instance=report)

    return render(request, 'admin_panel/edit_report.html', {'form': form})

@user_passes_test(is_admin)
def template_delete_report(request, report_id):
    """Admin can delete a report."""
    report = get_object_or_404(ReportTemplate, id=report_id)
    report.delete()
    messages.success(request, "Report deleted successfully!")
    return redirect('template_view_reports')







# views for budget management
from django.shortcuts import render, get_object_or_404, redirect
from council.models import EventBudget
from django.contrib import messages

def admin_event_budget_list(request):
    query = request.GET.get("search", "").strip()
    event_budgets = EventBudget.objects.all().order_by("-event_date")
    
    if query:
        # Search by event title
        event_budgets = event_budgets.filter(title__icontains=query)

        # If the query is a valid number (year), filter by year
        if query.isdigit() and len(query) == 4:
            event_budgets |= EventBudget.objects.filter(event_date__year=int(query))

    return render(
        request,
        "admin_panel/event_budget_list.html",
        {"event_budgets": event_budgets, "search_query": query},
    )


from django.shortcuts import render, redirect, get_object_or_404
from council.models import EventBudget, BudgetItem
from .forms import EventBudgetForm, BudgetItemForm
from django.forms import inlineformset_factory
from django.contrib import messages


def budget_list(request):
    budgets = EventBudget.objects.all()
    return render(request, 'admin_panel/budget_list.html', {'budgets': budgets})

from django.forms import inlineformset_factory
from .forms import EventBudgetForm, BudgetItemForm

def edit_budget(request, budget_id):
    budget = get_object_or_404(EventBudget, id=budget_id)
    BudgetItemFormSet = inlineformset_factory(
        EventBudget, BudgetItem, form=BudgetItemForm, extra=1, can_delete=True
    )

    if request.method == 'POST':
        form = EventBudgetForm(request.POST, instance=budget)
        formset = BudgetItemFormSet(request.POST, instance=budget)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, "Budget updated successfully.")
            return redirect('edit_budget', budget_id=budget.id)
        else:
            messages.error(request, "Fix the errors and try again.")
    else:
        form = EventBudgetForm(instance=budget)
        formset = BudgetItemFormSet(instance=budget)

    return render(request, 'admin_panel/edit_budget.html', {
        'form': form,
        'formset': formset,
    })

def delete_budget(request, pk):
    budget = get_object_or_404(EventBudget, pk=pk)
    budget.delete()
    messages.success(request, 'Budget deleted successfully!')
    return redirect('budget_list')






# views for event mNgement
from .models import Event
from .forms import EventForm

def event_management(request):
    events = Event.objects.all()
    return render(request, 'admin_panel/event_management.html', {'events': events})

def add_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Event added successfully!")
            return redirect('event_management')
    else:
        form = EventForm()
    return render(request, 'admin_panel/add_event.html', {'form': form})

def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, "Event updated successfully!")
            return redirect('event_management')
    else:
        form = EventForm(instance=event)
    return render(request, 'admin_panel/edit_event.html', {'form': form, 'event': event})

def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    messages.success(request, "Event deleted successfully!")
    return redirect('event_management')



# views for managing council memebers
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import CouncilMember, Coordinator
from .forms import CouncilMemberForm, CoordinatorForm

# ------------------------------
# VIEWS FOR MANAGING COUNCIL MEMBERS
# ------------------------------

def manage_council(request):
    if request.method == 'POST':
        form = CouncilMemberForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_council') + '?added=true')
    else:
        form = CouncilMemberForm()
    
    members = CouncilMember.objects.all()
    return render(request, 'admin_panel/manage_council.html', {
        'form': form,
        'members': members,
    })

def edit_council_member(request, pk):
    member = get_object_or_404(CouncilMember, pk=pk)
    if request.method == 'POST':
        form = CouncilMemberForm(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_council'))
    else:
        form = CouncilMemberForm(instance=member)
    
    return render(request, 'admin_panel/edit_council.html', {
        'form': form,
        'member': member,
    })

def delete_council(request, pk):
    member = get_object_or_404(CouncilMember, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect(reverse('manage_council') + '?deleted=true')


# ------------------------------
# VIEWS FOR MANAGING COORDINATORS
# ------------------------------

def manage_coordinators(request):
    coordinators = Coordinator.objects.all()
    form = CoordinatorForm()

    if request.method == 'POST':
        form = CoordinatorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_coordinators') + '?added=true')

    return render(request, 'admin_panel/manage_coordinators.html', {
        'coordinators': coordinators,
        'form': form,
    })

def edit_coordinator(request, pk):
    coordinator = get_object_or_404(Coordinator, pk=pk)
    if request.method == 'POST':
        form = CoordinatorForm(request.POST, request.FILES, instance=coordinator)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_coordinators'))
    else:
        form = CoordinatorForm(instance=coordinator)
    
    return render(request, 'admin_panel/edit_coordinator.html', {
        'form': form,
        'coordinator': coordinator,
    })

def delete_coordinator(request, pk):
    coordinator = get_object_or_404(Coordinator, pk=pk)
    if request.method == 'POST':
        coordinator.delete()
        return redirect(reverse('manage_coordinators') + '?deleted=true')




# views for team contact management
from .models import TeamMember
from .forms import TeamMemberForm

def manage_team(request):
    members = TeamMember.objects.all()
    form = TeamMemberForm()

    if request.method == 'POST':
        form = TeamMemberForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/custom-admin/manage-team/?added=true')

    return render(request, 'admin_panel/manage_team.html', {
        'members': members,
        'form': form
    })

def edit_team_member(request, pk):
    member = get_object_or_404(TeamMember, pk=pk)
    if request.method == 'POST':
        form = TeamMemberForm(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            return redirect('/custom-admin/manage-team/?updated=true')
    else:
        form = TeamMemberForm(instance=member)
    return render(request, 'admin_panel/edit_team_member.html', {'form': form})

def delete_team_member(request, pk):
    member = get_object_or_404(TeamMember, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect('/custom-admin/manage-team/?deleted=true')


# managing feedback
from level0.models import MoodFeedback
from django.contrib import messages

def feedback_list(request):
    feedbacks = MoodFeedback.objects.all().order_by('-submitted_at')
    return render(request, 'admin_panel/feedback_list.html', {'feedbacks': feedbacks})

def delete_feedback(request, pk):
    feedback = get_object_or_404(MoodFeedback, pk=pk)
    feedback.delete()
    messages.success(request, "Feedback deleted successfully.")
    return redirect('feedback_list')
