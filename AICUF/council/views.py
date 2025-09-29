from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.urls import reverse
from .forms import EventReportForm


from django.views.decorators.csrf import csrf_exempt
import json


# Create your views here.
def councillogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check credentials
        if username == 'executive_member' and password == 'Council@sju_aicuf1234':
            messages.success(request, 'Login successful!')
            print(f"Received username: {username}, password: {password}")
            return redirect(reverse('councilhomepage'))
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('councillogin')  # Redirect back to the login page

    return render(request, 'council/councillogin.html')


# views for councilhomepage

def councilhomepage(request):
    return render(request, 'council/councilhomepage.html', {})


# views for eventreport
def eventreport(request):
    print("🔵 eventreport view called!")


    if request.method == "POST":
        print("📝 Received POST request.")
        form = EventReportForm(request.POST)


        if form.is_valid():
            print("✅ Form is valid. Saving data...")
            form.save()
            print("✅ Form saved successfully! Redirecting to councilhomepage.")
            return redirect("councilhomepage")
        else:
            print("❌ Form is invalid!")


    else:
        print("🔄 Received GET request. Rendering form.")


    form = EventReportForm()
    return render(request, "council/eventreport.html", {"form": form})


# views for eventreportlist
from .models import EventReport
# To view event report from the database
from django.shortcuts import render


def eventreportlist(request):
    query = request.GET.get('search', '')  # Get search query from request
    reports = EventReport.objects.all().order_by("-event_date")  # Default: Show all
    if query:  # If a search query exists, filter reports based on event title
        reports = reports.filter(event_title__icontains=query)


    return render(request, "council/eventreportlist.html", {"reports": reports, "search_query": query})


from django.shortcuts import render, get_object_or_404, redirect
from .models import EventReport

def edit_event_report(request, report_id):
    report = get_object_or_404(EventReport, id=report_id)


    if request.method == "POST":
        report.event_title = request.POST["event_title"]
        report.event_date = request.POST["event_date"]
        report.event_report = request.POST["event_report"]
        report.save()
        return redirect("eventreportlist")  # Reload the same page with updates


    return redirect("eventreportlist")  # If GET request, just go back


# views for budgetinterface
def budgetinterface(request):
    return render(request, "council/budgetinterface.html", {})


# views for eventbudget
# saving event budget in database
import json
from django.shortcuts import render
from django.http import JsonResponse
from .models import EventBudget, BudgetItem
def eventsbudget(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            print("Received Data:", data)  # Debugging


            # Ensure required keys exist
            if not all(
                key in data
                for key in [
                    "event_title",
                    "event_date",
                    "event_month",
                    "total_amount",
                    "budget_items",
                ]
            ):
                return JsonResponse({"error": "Invalid data format"}, status=400)


            # Save event details
            event = EventBudget.objects.create(
                title=data["event_title"],
                event_date=data["event_date"],
                event_month=data["event_month"],
                total_amount=float(data["total_amount"]),
            )


            # Save budget items
            for item in data["budget_items"]:
                BudgetItem.objects.create(
                    event=event,
                    item_no=item["item_no"],
                    product=item["product"],
                    quantity=item["quantity"],
                    amount=float(item["amount"]),
                )


            return JsonResponse(
                {
                    "message": "Budget saved successfully!",
                    "redirect_url": reverse('councilhomepage'), 
                }
            )


        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON format"}, status=400)
        except Exception as e:
            print("Error:", str(e))  # Debugging
            return JsonResponse({"error": str(e)}, status=500)
    if request.method == "GET":
        return render(
            request, "council/eventbudget.html", {"months": get_months_list()}
        )




def get_months_list():
    return [
        (str(i), month)
        for i, month in enumerate(
            [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ],
            start=1,
        )
    ]



from django.shortcuts import render
from .models import EventBudget
from .forms import EventBudgetFilterForm




# @login_required
def eventbudgetlist(request):
    form = EventBudgetFilterForm(request.GET)
    event_budgets = EventBudget.objects.all().order_by("-event_date")


    if form.is_valid() and form.cleaned_data.get("event_month"):
        event_budgets = event_budgets.filter(
            event_month=form.cleaned_data["event_month"]
        )


    return render(
        request,
        "council/eventbudgetlist.html",
        {"event_budgets": event_budgets, "form": form},
    )


from django.contrib.auth.decorators import login_required

@login_required
def save_event_budget(request, event_id):
    if request.method == "POST":
        event = get_object_or_404(EventBudget, id=event_id)
        event.items.all().delete()  # Remove existing items to replace with new data


        item_nos = request.POST.getlist("item_no[]")
        products = request.POST.getlist("product[]")
        quantities = request.POST.getlist("quantity[]")
        amounts = request.POST.getlist("amount[]")


        total_amount = 0
        for i in range(len(item_nos)):
            item_no = item_nos[i]
            product = products[i]
            quantity = int(quantities[i])   
            amount = float(amounts[i])
            total = quantity * amount
            total_amount += total
            BudgetItem.objects.create(
                event=event,
                item_no=item_no,
                product=product,
                quantity=quantity,
                amount=amount,
                total_amount=total
            )
       
        event.total_amount = total_amount
        event.save()
        return JsonResponse({"status": "success", "message": "Budget saved successfully!"})
   
    return JsonResponse({"status": "error", "message": "Invalid request!"}, status=400)


# views for monthlybudget
from django.shortcuts import render
from django.db.models import Sum
from .models import EventBudget
from datetime import datetime




def monthlybudget(request):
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
    return render(request, "council/monthlybudget.html", context)



# views for attendance
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import EventAttendance, Attendee
import json
from student.models import StudentRegistration


def mark_attendance(request):
    if request.method == "POST":
        data = json.loads(request.body)
        event = EventAttendance.objects.create(
            event_name=data["event_name"],
            event_date=data["event_date"],
            event_place=data["event_place"],
        )


        for attendee in data["attendees"]:
            try:
                student = StudentRegistration.objects.get(register_number=attendee["register_number"])
                Attendee.objects.create(
                    event=event,
                    student=student,
                    register_number=attendee["register_number"],
                    name=attendee["name"],
                )
            except StudentRegistration.DoesNotExist:
                # Handle cases where the student isn't registered
                continue 


        return JsonResponse(
            {
                "message": "Attendance marked successfully!",
               "redirect_url": reverse('attendance_list'),
            }
        )


    return render(request, "council/attendance.html")


# views for attendance_list
def attendance_list(request):
    search_query = request.GET.get('q', '').strip()

    if search_query:
        events = EventAttendance.objects.filter(
            Q(event_name__icontains=search_query) | Q(event_date__icontains=search_query)
        ).prefetch_related('attendees')
    else:
        events = EventAttendance.objects.all().prefetch_related('attendees')

    return render(request, 'council/council_attendance_list.html', {
        'events': events,
        'search_query': search_query
    })


from student.models import ClaimAttendance
from django.contrib import messages
from django.db.models import Q

def manage_claims(request):
    claims = ClaimAttendance.objects.all()

    # Get search query from input
    search_query = request.GET.get('search', '')

    # Filter by event name or year from `from_date`
    if search_query:
        claims = claims.filter(
            Q(event_name__icontains=search_query) | Q(from_date__year__icontains=search_query)
        )

    # Implement Pagination (10 claims per page)
    paginator = Paginator(claims, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'council/manage_claims.html', {
        'claims': page_obj, 
        'search_query': search_query
    })

def update_claim_status(request, claim_id):
    claim = get_object_or_404(ClaimAttendance, id=claim_id)
    status = request.GET.get('status')

    if status in ['Approved', 'Rejected']:
        claim.status = status
        claim.save()
        messages.success(request, f"Claim status updated to '{status}' successfully.")
    else:
        messages.error(request, "Invalid status. Please try again.")
        
    return redirect('manage_claims')


from student.models import ClaimAttendance
   
def delete_claim(request, claim_id):
    claim = get_object_or_404(ClaimAttendance, id=claim_id)
    claim.delete()
    return redirect('manage_claims')


# views for e-certificate
from django.http import HttpResponse
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from .forms import CertificateForm
import os

def generate_certificate(request):
    if request.method == 'POST':
        form = CertificateForm(request.POST)
        if form.is_valid():
            coordinator = request.POST.get('coordinator')
            participant_name = request.POST.get('participant_name')
            event_name = request.POST.get('event_name')
            event_date = request.POST.get('date')
            email = request.POST.get('email')


            # Path to template image
            template_path = os.path.join('media', 'certificates', 'certificate_template.png')

            # Open and edit the template
            with Image.open(template_path).convert("RGB") as image:
                draw = ImageDraw.Draw(image)

                # Load fonts
                font_path_bold = 'static/fonts/JosefinSans-Bold.ttf'
                font_path_regular = 'static/fonts/Roboto-Regular.ttf'
                font_path_italic = 'static/fonts/Montserrat-MediumItalic.ttf'

                font_name = ImageFont.truetype( font_path_italic, 50)
                font_event = ImageFont.truetype(font_path_bold, 70)
                font_date = ImageFont.truetype(font_path_regular, 40)

                # Date - Positioned at the bottom-right corner
                image_width, image_height = image.size  # Extract image dimensions


                # Draw text on the certificate
                # Event Name - Centered below the university name
                event_text_width = font_event.getbbox(event_name)[2]  # Using .getbbox() for text width
                image_width = image.width
                draw.text(((image_width - event_text_width) // 2, 350), event_name, font=font_event, fill='black')

                # Participant Name - Centered below "This certificate is awarded to:"
                participant_text_width = font_name.getbbox(participant_name)[2]
                draw.text(((image_width - participant_text_width) // 2, 700), participant_name, font=font_name, fill='black')

                # Draw Coordinator Name (example: bottom-left corner)
                coordinator_text_width = font_name.getbbox(coordinator)[2]
                coordinator_x = (image_width - coordinator_text_width) // 2
                coordinator_y = int(0.72 * image_height)  # 3/4th from top
                draw.text((coordinator_x, coordinator_y), coordinator, font=font_name, fill='black')


                
                # Date - Positioned at the bottom-right corner
                draw.text((image_width - 300, image_height - 150), event_date, font=font_date, fill='black')

                # Save as in-memory file
                image_io = BytesIO()
                image.save(image_io, format='PNG')
                image_io.seek(0)

            # Return as downloadable file
            response = HttpResponse(image_io.getvalue(), content_type='image/png')
            response['Content-Disposition'] = f'attachment; filename="{participant_name}_certificate.png"'
            return response

    else:  
        form = CertificateForm()  # Show empty form on GET requests

    return render(request, 'council/generate_certificate.html', {'form': form})



# views for report template
from django.core.paginator import Paginator
from .models import ReportTemplate
from .forms import ReportTemplateForm

def submit_report(request):
    if request.method == 'POST':
        form = ReportTemplateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Report saved successfully! Redirecting to view reports...")
            return redirect('view_reports')
    else:
        form = ReportTemplateForm()
    return render(request, 'council/submit_report.html', {'form': form})

def view_reports(request):
    search_query = request.GET.get('search', '')
    reports = ReportTemplate.objects.filter(title__icontains=search_query) | ReportTemplate.objects.filter(date__icontains=search_query)
    if not reports.exists():
        message = "Report not found"
    else:
        message = ""

    paginator = Paginator(reports, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'council/view_reports.html', {'page_obj': page_obj, 'search_query': search_query})

def edit_report(request, report_id):  
    report = get_object_or_404(ReportTemplate, id=report_id)
    if request.method == 'POST':
        form = ReportTemplateForm(request.POST, instance=report)
        if form.is_valid():
            form.save()
            messages.success(request, "Report updated successfully! Redirecting to view reports...")
            return redirect('view_reports')
    else:
        form = ReportTemplateForm(instance=report)
    return render(request, 'council/edit_report.html', {'form': form})



from django.contrib.auth import logout

def council_logout(request):
    logout(request)  # Logs out the user
    return redirect('councillogin')  # Redirects to the council login page