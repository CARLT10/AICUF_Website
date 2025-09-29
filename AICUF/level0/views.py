from django.shortcuts import render,redirect
from django.urls import reverse
 
# Create your views here.
from admin_panel.models import Announcement
from admin_panel.models import Event
def dashboard(request):
    announcements = Announcement.objects.all().order_by('-created_at')[:5]  # Show latest 5
    events = Event.objects.all()  # Fetch events from DB
    return render(request, "level0/dashboard.html",  {"announcements": announcements, "events": events})

    # return render (request, 'level0/dashboard.html')

from admin_panel.models import CouncilMember
from admin_panel.models import CouncilMember, Coordinator

def aboutpage(request):
    announcements = Announcement.objects.all().order_by('-created_at')[:5]  # Show latest 5
    members = CouncilMember.objects.all()
    coordinators = Coordinator.objects.all()

    return render(request, 'level0/aboutpage.html', {
        "announcements": announcements,
        "members": members,
        "coordinators": coordinators

    })


from admin_panel.models import TeamMember

def contact(request):
    announcements = Announcement.objects.all().order_by('-created_at')[:5]  # Show latest 5
    team_members = TeamMember.objects.all()
    return render(request, 'level0/contact.html', {
        "announcements": announcements,
        "team_members": team_members
    })

# views.py
from .forms import MoodFeedbackForm

def feedback_mood_view(request):
    if request.method == 'POST':
        form = MoodFeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feedback_thankyou')
    else:
        form = MoodFeedbackForm()
    return render(request, 'level0/mood_feedback.html', {'form': form})

def feedback_thankyou(request):
    return render(request, 'level0/thank_you.html')


